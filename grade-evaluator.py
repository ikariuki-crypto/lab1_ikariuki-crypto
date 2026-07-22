import csv
import sys
import os

def load_csv_data():
    """
    Prompts the user for a filename, checks if it exists, 
    and extracts all fields into a list of dictionaries.
    """
    filename = input("Enter the name of the CSV file to process (e.g., grades.csv): ")
    
    if not os.path.exists(filename):
        print(f"Error: The file '{filename}' was not found.")
        sys.exit(1)
        
    if os.path.getsize(filename) == 0:
        print(f"Error: '{filename}' is empty. No data to process.")
        sys.exit(1)
        
    assignments = []
    
    try:
        with open(filename, mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                assignments.append({
                    'assignment': row['assignment'],
                    'group': row['group'].strip().capitalize(),
                    'score': float(row['score']),
                    'weight': float(row['weight'])
                })
        return assignments
    except Exception as e:
        print(f"An error occurred while reading the file: {e}")
        sys.exit(1)


def evaluate_grades(data):
    """
    Validates grades/weights, calculates GPA, determines status,
    and identifies eligible resubmissions.
    """
    if not data:
        print("Error: The CSV file contains no grade entries to evaluate.")
        sys.exit(1)

    print("\n--- Processing Grades ---")
    
    formative_weight = 0.0
    summative_weight = 0.0
    formative_score = 0.0
    summative_score = 0.0
    
    failed_formatives = []

    # Score range validation (0-100) & tracking failed formatives
    for row in data:
        assignment = row['assignment']
        score = row['score']
        weight = row['weight']
        group = row['group']

        if not (0 <= score <= 100):
            print(f"Error: Score for '{assignment}' ({score}) is out of range (0-100).")
            sys.exit(1)

        weighted_contrib = score * (weight / 100.0)

        if group == 'Formative':
            formative_weight += weight
            formative_score += weighted_contrib
            if score < 50.0:
                failed_formatives.append(row)
                
        elif group == 'Summative':
            summative_weight += weight
            summative_score += weighted_contrib
        else:
            print(f"Error: Unknown group '{group}' for '{assignment}'. Must be Formative or Summative.")
            sys.exit(1)

    # Weight validation checks
    if round(formative_weight, 2) != 60.0 or round(summative_weight, 2) != 40.0:
        print(f"Error: Formative weight sum ({formative_weight}) must be 60 and Summative ({summative_weight}) must be 40.")
        sys.exit(1)

    if round(formative_weight + summative_weight, 2) != 100.0:
        print("Error: Total weights do not sum to exactly 100.")
        sys.exit(1)

    # GPA Calculation
    total_grade = formative_score + summative_score
    gpa = (total_grade / 100.0) * 5.0

    # Pass/Fail Decision (>= 50% in BOTH Formative and Summative)
    passed_formative = formative_score >= 30.0
    passed_summative = summative_score >= 20.0
    status = "PASSED" if (passed_formative and passed_summative) else "FAILED"

    # Highest weight failed formative resubmission check
    resubmission_list = []
    if failed_formatives:
        max_weight = max(item['weight'] for item in failed_formatives)
        resubmission_list = [item['assignment'] for item in failed_formatives if item['weight'] == max_weight]

    # Report Output
    print(f"Formative Score : {formative_score:.2f} / 60.0")
    print(f"Summative Score : {summative_score:.2f} / 40.0")
    print(f"Total Grade     : {total_grade:.2f}%")
    print(f"Calculated GPA  : {gpa:.2f} / 5.0")
    print(f"Final Standing  : {status}")
    print("-------------------------")
    
    if resubmission_list:
        print(f"Resubmission Eligible Formative Assignment(s): {', '.join(resubmission_list)}")
    else:
        print("Resubmission Eligible Formative Assignment(s): None")
    print("-------------------------\n")


if __name__ == "__main__":
    course_data = load_csv_data()
    evaluate_grades(course_data)
