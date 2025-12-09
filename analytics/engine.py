from django.db.models import F
from .models import ChildScore, AIRecommendation
from games.models import GameSession, GameSkill

class TalentEngine:
    """
    موتور تحلیل استعداد (نسخه اصلاح شده)
    """
    
    def process_session(self, session_id):
        # 1. دریافت اطلاعات نشست بازی
        try:
            session = GameSession.objects.get(id=session_id)
        except GameSession.DoesNotExist:
            return

        child = session.child
        game = session.game
        
        # اگر بازی تمام نشده، تحلیل نمی‌کنیم
        if not session.is_completed:
            return

        # 2. داده‌های ورودی
        play_data = session.play_data or {}
        duration = play_data.get('duration', 60)
        mistakes = play_data.get('mistakes', 0)
        
        # 3. محاسبه امتیاز هوشمند (بر اساس سن)
        final_score = self._calculate_smart_score(child, game, duration, mistakes)
        
        # 4. ذخیره در مهارت‌ها
        skills = GameSkill.objects.filter(game=game)
        for skill in skills:
            # نکته مهم: اینجا فقط final_score را می‌فرستیم
            self._update_child_score(child, skill.intelligence, final_score, skill.weight_percentage)

        # 5. تولید پیام برای والد
        if final_score > 80:
            AIRecommendation.objects.create(
                child=child,
                message=f"تبریک! {child.nickname} در بازی '{game.title}' عملکرد عالی داشت."
            )

    def _calculate_smart_score(self, child, game, duration, mistakes):
        """
        محاسبه امتیاز با در نظر گرفتن سن کودک و سختی بازی
        """
        try:
            age_months = child.age_in_months
        except:
            age_months = 36 # پیش‌فرض 3 سال
            
        game_level = game.difficulty # 1, 2, 3
        expected_time = 60 
        
        score = 100
        score -= (mistakes * 10)
        
        if duration < expected_time:
            score += 10
        elif duration > (expected_time * 2):
            score -= 20
            
        # اگر بازی ساده است ولی کودک بزرگ است، امتیاز کم می‌شود
        if game_level == 1 and age_months > 48:
            score = score * 0.7
            
        return max(0, min(100, int(score)))

    def _update_child_score(self, child, intelligence, performance, weight):
        """
        آپدیت کردن امتیاز کلی کودک
        """
        score_obj, created = ChildScore.objects.get_or_create(
            child=child, 
            intelligence=intelligence
        )
        
        old_score = score_obj.score
        impact = (weight / 100)
        
        # فرمول میانگین متحرک
        new_score = (old_score * 0.8) + (performance * 0.2 * impact)
        
        if new_score < old_score and performance > 50:
             new_score = old_score

        score_obj.score = min(int(new_score) + 1, 100)
        score_obj.save()
