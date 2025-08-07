# Test script untuk memverifikasi logika scoring
import sys
sys.path.append('.')

# Simulasi fungsi hitung_poin_level
def hitung_poin_level(level, langkah_actual):
    target_langkah_optimal = {
        1: 25,  # Level 1 - jalur optimal sekitar 25 langkah
        2: 35,  # Level 2 - jalur optimal sekitar 35 langkah  
        3: 45   # Level 3 - jalur optimal sekitar 45 langkah
    }
    
    target = target_langkah_optimal[level]
    base_poin = 1000  # Poin dasar untuk menyelesaikan level
    
    if langkah_actual <= target:
        # Bonus untuk efisiensi
        efisiensi_bonus = int((target - langkah_actual + 1) * 50)
        total_poin_level = base_poin + efisiensi_bonus
        grade = "★★★ EXCELLENT!"
    elif langkah_actual <= target * 1.5:
        # Poin normal dengan sedikit pengurangan
        pengurangan = int((langkah_actual - target) * 20)
        total_poin_level = max(base_poin - pengurangan, 500)
        grade = "★★ GOOD"
    else:
        # Poin rendah untuk pergerakan tidak efisien
        pengurangan = int((langkah_actual - target) * 30)
        total_poin_level = max(base_poin - pengurangan, 200)
        grade = "★ NEEDS IMPROVEMENT"
    
    return total_poin_level, grade

print("=== TEST SISTEM SCORING ===")
print()

# Test berbagai skenario
test_cases = [
    (1, 20, "Level 1 - Perfect run"),
    (1, 25, "Level 1 - Target optimal"),
    (1, 35, "Level 1 - Good run"),
    (1, 50, "Level 1 - Needs improvement"),
    (2, 30, "Level 2 - Perfect run"),
    (2, 35, "Level 2 - Target optimal"),
    (2, 45, "Level 2 - Good run"),
    (2, 60, "Level 2 - Needs improvement"),
    (3, 40, "Level 3 - Perfect run"),
    (3, 45, "Level 3 - Target optimal"),
    (3, 60, "Level 3 - Good run"),
    (3, 80, "Level 3 - Needs improvement"),
]

for level, langkah, deskripsi in test_cases:
    poin, grade = hitung_poin_level(level, langkah)
    print(f"{deskripsi}: {langkah} langkah → {poin} poin ({grade})")

print()
print("=== SIMULASI GAME PERFECT ===")
total_poin_perfect = 0
for level in [1, 2, 3]:
    target = [25, 35, 45][level-1] - 5  # 5 langkah di bawah target
    poin, grade = hitung_poin_level(level, target)
    total_poin_perfect += poin
    print(f"Level {level}: {target} langkah → {poin} poin ({grade})")

print(f"\nTotal Perfect Game: {total_poin_perfect} poin")

if total_poin_perfect >= 3500:
    final_grade = "🏆 MASTER NAVIGATOR!"
elif total_poin_perfect >= 2500:
    final_grade = "🥇 EXCELLENT PLAYER!"
elif total_poin_perfect >= 1500:
    final_grade = "🥈 GOOD EFFORT!"
else:
    final_grade = "🥉 KEEP PRACTICING!"

print(f"Final Grade: {final_grade}")
