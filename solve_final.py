import pandas as pd

def find_hidden_message(csv_file='mouse_velocities.csv'):
    """
    Solves the challenge by interpreting velocity_x as an ASCII code
    when velocity_y is exactly zero.
    """
    try:
        # 1. Load the data
        df = pd.read_csv(csv_file)

        # 2. Filter the data for rows where velocity_y is exactly 0
        # This directly follows the "set velocity_y to zero" instruction.
        message_df = df[df['velocity_y'] == 0]

        # 3. Extract the velocity_x values from these specific rows
        ascii_codes = message_df['velocity_x'].tolist()

        # 4. Convert each ASCII code into a character and build the final string
        # We use int() to ensure the number is a whole number.
        hidden_message = ''.join([chr(int(code)) for code in ascii_codes])
        
        print("Found the hidden message:")
        print(hidden_message)
        
        return hidden_message

    except FileNotFoundError:
        print(f"Error: The file '{csv_file}' was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == '__main__':
    final_answer = find_hidden_message()
    if final_answer:
        print("\nNow, try verifying this message with 'check_answer.py'.")