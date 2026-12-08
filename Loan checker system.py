#Loan checker system

#Phase 1 : Policy setup

MIN_AGE = 21
MAX_AGE = 60

ALLOWED_EMPLOYMENT = {"salaried","self employed"}

MIN_INCOME = 25000
MAX_INCOME = 60000
MAX_FOIR = 50
MIN_LOAN = 50000
MAX_LOAN = 2500000
ALLOWED_TENURE = (12,24,36,48,60)

INTEREST_RATES = {"excellent": 11,"good": 13.5,'fair': 16,"poor": 0.0}

print("="*50)
print(f"{"PYTHONGURUKOOL FINSERV - LOANCHECK":^50}:")
print(f"{"Personal loan Eligibility Engine":^50}")
print("="*50)

print("---NEW APPLICATION---")

full_name = input("enter your full name :")
age = int(input("ENTER AGE :"))
emp_type = input("Employment type(salaried/self employed) :")
emp_type = emp_type.strip()
emp_type = emp_type.lower()
mon_income = float(input("Monthly income :"))
CIBIL_score = int(input("Enter CIBIL score :"))
existing_loan = int(input("Existing loan amount :"))
Loan_amount = float(input("Loan Amount :"))
tenure = int(input("Tenure 12,24,36,48,60  "))

#Phase 2

if MIN_AGE <= age <= MAX_AGE:
    print("Age check : Pass")
else:
    print("Age check : Fail")

if emp_type in ALLOWED_EMPLOYMENT:
    print("valid employment")
else:
    print("Invalid employment")

if mon_income >= MIN_INCOME:
    print("Valid income")
else:
    print("Invalid income")

if 750 <= CIBIL_score <= 900:
    print("Credit band : excellent")
elif 700 <= CIBIL_score <= 749:
    print("Credit band : good")
elif 650 <= CIBIL_score <= 699:
    print("Credit band : fair") 
elif 300 <= CIBIL_score <= 649:
    print("Credit band : failed ")
else:
    print("Something wrong!!")

if MIN_LOAN <= Loan_amount <= MAX_LOAN:
    print("Valid loan amount")
else:
    print("Inavlid loan amount")

if tenure in ALLOWED_TENURE:
    print("Valid tenure")
else:
    "Inavlid tenure"

#Phase 3

def is_valid_age(age):
    return MIN_AGE <= age <= MAX_AGE

def is_valid_employment(emp_type):
    return emp_type in ALLOWED_EMPLOYMENT

def is_valid_income(mon_income):
    return mon_income >= MIN_INCOME

def is_valid_loan_amount(Loan_amount):
    return MIN_LOAN <= Loan_amount <= MAX_LOAN

def is_valid_tenure(tenure):
    return tenure in ALLOWED_TENURE

def get_credit_band(score):
    if 750 <= score <= 900:
        return "excellent"
    elif 700 <= score <= 749:
        return "good"
    elif 650 <= score <= 699:
        return "fair"
    elif 300 <= score <= 649:
        return "poor"
    else:
        return "Invalid"

INTEREST_RATES = {"excellent": 11,"good": 13.5,'fair': 16,"poor": 0.0}
band=get_credit_band(CIBIL_score)
def get_interest_rate(band):
    return INTEREST_RATES[band]

def calculate_emi(principal, annual_rate, months):

    monthly_rate = annual_rate / (12 * 100)

    if monthly_rate == 0:
        return principal / months

    emi = (
        principal * monthly_rate * (1 + monthly_rate)**months
    ) / (
        (1 + monthly_rate)**months - 1
    )

    return emi

#Phase 4

def create_customer(full_name, age, emp_type, mon_income,
                    cibil_score, existing_loan, loan_amount, tenure):

    customer = {
        "name": full_name,
        "application_id": "PGN-LH-GHR" + full_name[:3].upper() + str(age),
        "age": age,
        "employment": emp_type,
        "monthly_income": mon_income,
        "cibil_score": cibil_score,
        "existing_loan": existing_loan,
        "loan_amount": loan_amount,
        "tenure": tenure
    }

    return customer

# Phase 5 : Collect Existing EMIs

def collect_existing_emis():

    emis = []

    number_of_loans = int(input("Enter number of existing loans: "))

    for i in range(number_of_loans):

        emi = float(input(f"Enter EMI of loan {i+1}: "))

        while emi < 0:
            print("EMI cannot be negative")
            emi = float(input(f"Re-enter EMI of loan {i+1}: "))

        emis.append(emi)

    total_existing_emi = sum(emis)

    print("Existing EMIs:", emis)
    print("Total Existing EMI:", total_existing_emi)

    return total_existing_emi

# Phase 6 : FOIR Calculation

def calculate_foir(existing_emi, new_emi, monthly_income):

    total_emi = existing_emi + new_emi

    foir = (total_emi / monthly_income) * 100

    return foir

MAX_FOIR=50

# Phase 7 : Maximum EMI Eligibility

def calculate_available_emi(monthly_income, existing_emi):

    maximum_emi = monthly_income * MAX_FOIR / 100

    available_emi = maximum_emi - existing_emi

    if available_emi < 0:
        available_emi = 0

    return available_emi

# Phase 8 : Maximum Loan Eligibility

def calculate_maximum_loan(available_emi, annual_rate, months):

    monthly_rate = annual_rate / (12 * 100)

    if monthly_rate == 0:
        maximum_loan = available_emi * months

    else:
        maximum_loan = (
            available_emi *
            ((1 + monthly_rate) ** months - 1)
        ) / (
            monthly_rate * (1 + monthly_rate) ** months
        )

    return min(maximum_loan, MAX_LOAN)

# Phase 9 : Final Loan Decision

def check_loan_eligibility(customer, existing_emi):

    income = customer["monthly_income"]
    loan_amount = customer["loan_amount"]
    tenure = customer["tenure"]
    score = customer["cibil_score"]
    age = customer["age"]
    employment = customer["employment"]

    band = get_credit_band(score)

    # Basic eligibility checks

    if not is_valid_age(age):
        return "Rejected: Age criteria not satisfied"

    if not is_valid_employment(employment):
        return "Rejected: Employment criteria not satisfied"

    if not is_valid_income(income):
        return "Rejected: Minimum income criteria not satisfied"

    if not is_valid_loan_amount(loan_amount):
        return "Rejected: Loan amount is invalid"

    if not is_valid_tenure(tenure):
        return "Rejected: Loan tenure is invalid"

    if band == "Invalid":
        return "Rejected: Invalid CIBIL score"

    if band == "poor":
        return "Rejected: Poor credit score"

    # Interest rate

    annual_rate = get_interest_rate(band)

    # Proposed EMI

    new_emi = calculate_emi(
        loan_amount,
        annual_rate,
        tenure
    )

    # FOIR calculation

    foir = calculate_foir(
        existing_emi,
        new_emi,
        income
    )

    # Maximum available EMI

    available_emi = calculate_available_emi(
        income,
        existing_emi
    )

    # Maximum loan amount

    maximum_loan = calculate_maximum_loan(
        available_emi,
        annual_rate,
        tenure
    )

    print("\n---------- LOAN ASSESSMENT ----------")

    print("Customer Name:", customer["name"])
    print("Application ID:", customer["application_id"])
    print("Credit Band:", band)
    print("Interest Rate:", annual_rate, "%")
    print("Proposed EMI: ₹", round(new_emi, 2))
    print("Existing EMI: ₹", round(existing_emi, 2))
    print("FOIR:", round(foir, 2), "%")
    print("Maximum Eligible EMI: ₹", round(available_emi, 2))
    print("Maximum Eligible Loan: ₹", round(maximum_loan, 2))

    if foir <= MAX_FOIR and loan_amount <= maximum_loan:

        return "APPROVED: Customer satisfies the defined eligibility checks"

    else:

        return "REJECTED: FOIR or loan affordability criteria not satisfied"

# MAIN PROGRAM

customer = create_customer(
    full_name,
    age,
    emp_type,
    mon_income,
    CIBIL_score,
    existing_loan,
    Loan_amount,
    tenure
)

existing_emi = collect_existing_emis()

decision = check_loan_eligibility(
    customer,
    existing_emi
)

print("\n========== FINAL RESULT ==========")
print(decision)
print("==================================")