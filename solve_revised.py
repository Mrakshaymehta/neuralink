import pandas as pd
import matplotlib.pyplot as plt

def solve_challenge_revised(csv_file='mouse_velocities.csv'):
    """
    Reconstructs and plots the mouse's path from velocity data,
    using velocity_y as a "pen-down" indicator.
    """
    time_step = 0.015

    # Load the velocity data
    df = pd.read_csv(csv_file)

    # Calculate displacements
    df['dx'] = df['velocity_x'] * time_step
    df['dy'] = df['velocity_y'] * time_step  # Still needed for path calculation

    # Calculate absolute positions by cumulative sum
    df['x'] = df['dx'].cumsum()
    df['y'] = df['dy'].cumsum()

    # Create a 'pen_down' column. The pen is down when velocity_y is not zero.
    df['pen_down'] = df['velocity_y'] != 0

    # Plotting the path
    plt.figure(figsize=(12, 4))
    
    # Iterate through the data and plot segments only when the pen is down
    for i in range(1, len(df)):
        if df.loc[i, 'pen_down'] and df.loc[i-1, 'pen_down']:
            # Plot a line segment from the previous point to the current one
            plt.plot([df.loc[i-1, 'x'], df.loc[i, 'x']],
                     [-df.loc[i-1, 'y'], -df.loc[i, 'y']], # Invert Y-axis
                     color='blue')

    plt.title('Reconstructed Mouse Handwriting (Revised Method)')
    plt.xlabel('X Position')
    plt.ylabel('Y Position')
    plt.grid(True)
    plt.axis('equal')
    plt.show()

if __name__ == '__main__':
    solve_challenge_revised()