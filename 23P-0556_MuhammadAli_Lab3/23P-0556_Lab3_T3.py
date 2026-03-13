
import random

def play_innings(team_name):
    outcomes = [0, 1, 2, 3, 4, 6, 'W']
    weights = [0.30, 0.25, 0.15, 0.05, 0.12, 0.08, 0.05] 
    
    total_runs = 0
    wickets = 0
    batsman_scores = [0] * 12
    batsman_balls = [0] * 12
    current_batsmen = [1, 2] # indexes of batsman 1 and 2

    striker_idx = 0 # 0 for first, 1 for second

    fall_of_wickets = []
    
    for ball in range(1, 121):
        if wickets >= 10: break # all out
        
        res = random.choices(outcomes, weights=weights)[0]
        striker = current_batsmen[striker_idx]
        batsman_balls[striker] += 1
        
        if res == 'W':
            wickets += 1
            fall_of_wickets.append(f"{total_runs}/{wickets} ({ball//6}.{ball%6} ov)")
            if wickets < 10:
                current_batsmen[striker_idx] = wickets + 2 # new batsman 
        else:
            total_runs += res
            batsman_scores[striker] += res
            
            #if odd like single , 3 so batsman on strike changes
            if res % 2 != 0:
                striker_idx = 1 - striker_idx
        
        # over fininshed batsman change
        if ball % 6 == 0:
            striker_idx = 1 - striker_idx

    return total_runs, wickets, batsman_scores, batsman_balls, fall_of_wickets


def print_scorecard(team, runs, wks, b_scores, b_balls, fow):
    print(f"\n--- {team} Scorecard ---")
    print(f"{'Batsman':<15} {'Runs':<6} {'Balls':<6}")
    for i in range(1, 12):
        if b_balls[i] > 0 or i <= wks + 2:
            print(f"Batsman {i:<8} {b_scores[i]:<6} {b_balls[i]:<6}")
    print(f"TOTAL: {runs}/{wks} in 20.0 overs")
    print(f"Fall of Wickets: {', '.join(fow)}")

# match playing
t1_runs, t1_wks, t1_bs, t1_bb, t1_fow = play_innings("Peshawar Zalmi")
t2_runs, t2_wks, t2_bs, t2_bb, t2_fow = play_innings("Islamabad United")

print_scorecard("Peshawar Zalmi", t1_runs, t1_wks, t1_bs, t1_bb, t1_fow)
print_scorecard("Islamabad United", t2_runs, t2_wks, t2_bs, t2_bb, t2_fow)

print("\n" + "="*30)
if t1_runs > t2_runs:
    print(f"RESULT: Peshawar Zalmi won by {t1_runs - t2_runs} runs!")
elif t2_runs > t1_runs:
    print(f"RESULT: Islamabad United won by {10 - t2_wks} wickets!")
else:
    print("RESULT: It's a Tie!")
print("="*30)