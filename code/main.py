import sys
import pandas as pd

def main():
	path = 'Dataset/claims/claims.csv'
	try:
		df = pd.read_csv(path)
	except FileNotFoundError:
		print(f"File not found: {path}")
		sys.exit(1)
	except Exception as e:
		print(f"Error reading file: {e}")
		sys.exit(1)

	# Print first 5 rows
	print("First 5 rows:")
	print(df.head(5).to_string(index=False))

	# Print column names
	print("\nColumns:")
	for col in df.columns:
		print(col)

if __name__ == '__main__':
	main()

