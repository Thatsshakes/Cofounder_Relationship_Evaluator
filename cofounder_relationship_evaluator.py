def evaluate_likert_cofounders():
    # 1. My Defined 10 parameters and their weights
    parameters = {
        "Capital Contribution Balance": 0.15,
        "Financial Risk Tolerance": 0.15,
        "Exit Strategy & Valuation Goals": 0.12,
        "Equity & Vesting Agreement": 0.12,
        "Funding & Dilution Philosophy": 0.10,
        "Financial Transparency & Credibility": 0.10,
        "Salary vs. Sweat Equity Timeline": 0.08,
        "Cash Flow & Burn Rate Discipline": 0.08,
        "Financial Governance & Control": 0.05,
        "Emergency Personal Capital Reserve": 0.05
    }
    
    # 2. My Defined Likert scale choices to map my point scale (out of 10)
    likert_scale = {
        1: {"text": "strongly disagree", "points": 2},
        2: {"text": "disagree",          "points": 4},
        3: {"text": "good",              "points": 6},
        4: {"text": "agree",             "points": 8},
        5: {"text": "strongly agree",    "points": 10}
    }
    
    print("=" * 65)
    print("      🚀 STARTUP CO-FOUNDER FINANCIAL COMPATIBILITY EVALUATOR 🚀")
    print("=" * 65)
    
    weighted_score = 0.0
    critical_red_flags = 0
    question_number = 1
   
    for param, weight in parameters.items():
        print(f"\n📝 [Question {question_number}/10] {param}")
        print("How well do you and your co-founder agree on this aspect?")
        
        # Display the 5 choices dynamically
        for key, value in likert_scale.items():
            print(f"  {key}. {value['text'].title()}")
            
        while True:
            try:
                choice = int(input("Select option (1-5): "))
                if choice in likert_scale:
                   
                    actual_points = likert_scale[choice]["points"]
                  
                    weighted_score += actual_points * weight
                    
                    if actual_points <= 4.0 and weight >= 0.12:
                        critical_red_flags += 1
                        
                    break 
                else:
                    print("Invalid option. Please pick a number from 1 to 5.")
            except ValueError:
                print("Invalid input. Please enter a valid number.")
                
        question_number += 1 
        
    final_score = round(weighted_score, 2)
    
    print("\n" + "=" * 65)
    print("                    📊 VENTURE COMPATIBILITY DIAGNOSIS                    ")
    print("=" * 65)
    print(f"Calculated Co-Founder Financial Alignment: {final_score} / 10.0")
    
    # 4. Final Decision Logic
    if final_score >= 8.0 and critical_red_flags == 0:
        conclusion = "🟢 GREAT CHOICE"
        guidance = "Exceptional co-founder alignment. Your financial risk models and corporate milestones match perfectly. This creates a highly stable environment to build a scalable enterprise."
    elif final_score >= 6.0 and critical_red_flags <= 1:
        conclusion = "🟡 SAFE TO PROCEED"
        guidance = "Solid operational foundations, but moderate operational friction exists. Ensure you draft a concrete, ironclad Founder's Agreement mapping out vesting schedules and cash rules before moving ahead."
    else:
        conclusion = "🔴 PROCEED WITH CAUTION"
        if critical_red_flags > 0:
            guidance = "Warning: Extreme divergence detected in critical foundational components (such as Equity Splits or Capital Expectations). Moving forward without restructuring these terms presents a severe threat of litigation or operational stall."
        else:
            guidance = "General financial misalignment. Discrepancies across cash flow management, salary requirements, and burn rates make structural corporate unity highly volatile."
            
    print(f"Evaluation Decision: {conclusion}")
    print(f"Strategic Action Plan: {guidance}")
    print("=" * 65)

if __name__ == "__main__":
    evaluate_likert_cofounders()

