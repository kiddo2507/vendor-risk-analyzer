from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def analyze_vendor_risk(vendor_info: str) -> str:
    prompt = f"""
    You are a vendor risk assessment expert specializing in third-party risk management.
    
    Analyze the following vendor information and provide a structured risk assessment:
    
    Vendor Information:
    {vendor_info}
    
    Provide your assessment in exactly this format:
    
    VENDOR RISK ASSESSMENT REPORT
    ==============================
    
    1. FINANCIAL RISK: [Low/Medium/High]
       Reasoning: [2-3 sentences]
    
    2. COMPLIANCE RISK: [Low/Medium/High]
       Reasoning: [2-3 sentences]
    
    3. OPERATIONAL RISK: [Low/Medium/High]
       Reasoning: [2-3 sentences]
    
    4. CYBERSECURITY RISK: [Low/Medium/High]
       Reasoning: [2-3 sentences]
    
    5. OVERALL RISK SCORE: [1-10]
    
    6. KEY RISK FLAGS:
       - [Flag 1]
       - [Flag 2]
       - [Flag 3]
    
    7. RECOMMENDATION: [Approve/Approve with Conditions/Reject]
       Action Items: [2-3 specific next steps]
    """
    
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=100
    )
    
    return response.choices[0].message.content

def main():
    print("=" * 50)
    print("VENDOR RISK ANALYZER — Powered by Groq AI")
    print("=" * 50)
    print()
    
    print("Enter vendor details below.")
    print("Include: company name, industry, size, location, services provided")
    print("Type 'done' on a new line when finished.")
    print()
    
    lines = []
    while True:
        line = input()
        if line.strip().lower() == 'done':
            break
        lines.append(line)
    
    vendor_info = "\n".join(lines)
    
    if not vendor_info.strip():
        print("No vendor information provided. Exiting.")
        return
    
    print()
    print("Analyzing vendor risk... please wait.")
    print()
    
    result = analyze_vendor_risk(vendor_info)
    print(result)
    
    save = input("\nSave report to file? (y/n): ").strip().lower()
    if save == 'y':
        filename = f"risk_report_{vendor_info[:20].replace(' ', '_')}.txt"
        with open(filename, 'w') as f:
            f.write(result)
        print(f"Report saved as {filename}")

if __name__ == "__main__":
    main()