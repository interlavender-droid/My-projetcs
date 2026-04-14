import pandas as pd
import argparse
import sys
import traceback
import os

def main():
    # 1. Setup CLI Arguments
    parser = argparse.ArgumentParser(description="Clean and format scraped Upwork data")
    parser.add_argument("--file", type=str, required=True, help="Path to the Excel file to clean")
    parser.add_argument("--o", type=str, help="Optional: Path to save the clean file (if omitted, it overwrites the input)")
    args = parser.parse_args()

    try:
        if not os.path.exists(args.file):
            print(f"Error: The file '{args.file}' does not exist.")
            return

        print(f"Opening file: {args.file}...")
        df = pd.read_excel(args.file)

        # 2. Regex to handle $50, $50.00, and $1,000 (with commas)
        money_pattern = r'\$([\d,]+\.?\d*)'

        print("Extracting financial data...")
        # Extract and remove commas so they can be converted to numbers
        df["Fixed Pay"] = df['EstBudget'].str.extract(money_pattern).str.replace(',', '')
        df["Hourly Min"] = df['jobType'].str.extract(money_pattern).str.replace(',', '')
        df["Hourly Max"] = df['jobType'].str.extract(r'\$\d+[\d,.]*\s\-\s\$([\d,]+\.?\d*)').str.replace(',', '')

        # Convert columns to numeric (float), invalid data becomes NaN
        for col in ["Fixed Pay", "Hourly Min", "Hourly Max"]:
            df[col] = pd.to_numeric(df[col], errors='coerce')

        # 3. Vectorized Budget Update
        # Merges the budget into the jobType column for better readability
        mask = df['EstBudget'].notna()
        if mask.any():
            clean_budget = df.loc[mask, 'EstBudget'].str.replace("Est. budget:", "", case=False).str.strip()
            df.loc[mask, 'jobType'] = df.loc[mask, 'jobType'].astype(str) + " : " + clean_budget

        # 4. Final Cleanup
        if 'EstBudget' in df.columns:
            df = df.drop(columns=['EstBudget'])

        # 5. Determine output path
        output_destination = args.o if args.o else args.file
        
        print(f"Saving cleaned data to: {output_destination}")
        df.to_excel(output_destination, index=False)
        print("Success: Process complete!")

    except PermissionError:
        print(f"FAILED: Permission denied. Please close '{args.file}' in Excel and try again.")
    except Exception as e:
        print("\n--- CRITICAL ERROR ---")
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()
    