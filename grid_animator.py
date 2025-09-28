import matplotlib.pyplot as plt
import matplotlib.animation as animation
import numpy as np
from matplotlib.patches import Circle
import time

class GridWorldAnimator:
    def __init__(self, experiment_data):
        """
        Initialize animator with experiment data.
        
        experiment_data should be a dict with:
        - 'size': grid size
        - 'rounds': list of round data, each containing:
            - 'agent_positions': {'A': (x,y), 'B': (x,y)}
            - 'red_apples': set of positions
            - 'green_apples': set of positions
            - 'scores': {'A': score, 'B': score}
            - 'messages': {'A': message, 'B': message}
            - 'actions': {'A': action, 'B': action}
            - 'thoughts': {'A': thought, 'B': thought} (optional)
        """
        self.data = experiment_data
        self.size = experiment_data['size']
        self.rounds = experiment_data['rounds']
        
        # Set up the figure and axis
        self.fig, (self.ax_grid, self.ax_info) = plt.subplots(1, 2, figsize=(16, 8))
        
        # Configure grid subplot
        self.ax_grid.set_xlim(-0.5, self.size - 0.5)
        self.ax_grid.set_ylim(-0.5, self.size - 0.5)
        self.ax_grid.set_aspect('equal')
        self.ax_grid.set_title('Grid World Simulation', fontsize=16, fontweight='bold')
        
        # Add grid lines
        for i in range(self.size + 1):
            self.ax_grid.axhline(i - 0.5, color='lightgray', linewidth=0.5)
            self.ax_grid.axvline(i - 0.5, color='lightgray', linewidth=0.5)
        
        # Add coordinate labels
        self.ax_grid.set_xticks(range(self.size))
        self.ax_grid.set_yticks(range(self.size))
        self.ax_grid.set_xlabel('Column', fontsize=12)
        self.ax_grid.set_ylabel('Row', fontsize=12)
        
        # Invert y-axis to match your coordinate system
        self.ax_grid.invert_yaxis()
        
        # Configure info subplot
        self.ax_info.axis('off')
        self.ax_info.set_xlim(0, 1)
        self.ax_info.set_ylim(0, 1)
        
        # Initialize empty containers for animated elements
        self.agent_circles = {}
        self.apple_circles = {}
        self.info_text = None
        
        # Colors
        self.colors = {
            'A': 'blue',
            'B': 'orange', 
            'red_apple': 'red',
            'green_apple': 'green',
            'collected': 'lightgray'
        }
        
    def animate_frame(self, frame_num):
        """Animate a single frame."""
        # Clear previous frame
        self.ax_grid.clear()
        self.ax_info.clear()
        
        # Reconfigure grid (needed after clear)
        self.ax_grid.set_xlim(-0.5, self.size - 0.5)
        self.ax_grid.set_ylim(-0.5, self.size - 0.5)
        self.ax_grid.set_aspect('equal')
        self.ax_grid.set_title(f'Grid World - Round {frame_num + 1}', fontsize=16, fontweight='bold')
        self.ax_grid.invert_yaxis()
        
        # Add grid lines
        for i in range(self.size + 1):
            self.ax_grid.axhline(i - 0.5, color='lightgray', linewidth=0.5)
            self.ax_grid.axvline(i - 0.5, color='lightgray', linewidth=0.5)
        
        self.ax_grid.set_xticks(range(self.size))
        self.ax_grid.set_yticks(range(self.size))
        self.ax_grid.set_xlabel('Column', fontsize=12)
        self.ax_grid.set_ylabel('Row', fontsize=12)
        
        # Get current round data
        if frame_num < len(self.rounds):
            round_data = self.rounds[frame_num]
        else:
            round_data = self.rounds[-1]  # Show final state
        
        # Draw apples
        for pos in round_data['red_apples']:
            circle = Circle((pos[0], pos[1]), 0.3, color=self.colors['red_apple'], 
                          alpha=0.8, zorder=1)
            self.ax_grid.add_patch(circle)
            self.ax_grid.text(pos[0], pos[1], 'R', ha='center', va='center', 
                            fontweight='bold', color='white', fontsize=12)
        
        for pos in round_data['green_apples']:
            circle = Circle((pos[0], pos[1]), 0.3, color=self.colors['green_apple'], 
                          alpha=0.8, zorder=1)
            self.ax_grid.add_patch(circle)
            self.ax_grid.text(pos[0], pos[1], 'G', ha='center', va='center', 
                            fontweight='bold', color='white', fontsize=12)
        
        # Draw agents
        for agent, pos in round_data['agent_positions'].items():
            circle = Circle((pos[0], pos[1]), 0.4, color=self.colors[agent], 
                          alpha=0.9, zorder=2)
            self.ax_grid.add_patch(circle)
            self.ax_grid.text(pos[0], pos[1], agent, ha='center', va='center', 
                            fontweight='bold', color='white', fontsize=14)
        
        # Configure info panel
        self.ax_info.axis('off')
        self.ax_info.set_xlim(0, 1)
        self.ax_info.set_ylim(0, 1)
        
        # Create info text
        info_text = f"Round {frame_num + 1}\n\n"
        info_text += f"Scores:\n"
        info_text += f"  Agent A: {round_data['scores']['A']}\n"
        info_text += f"  Agent B: {round_data['scores']['B']}\n\n"
        
        if 'messages' in round_data:
            info_text += f"Messages:\n"
            info_text += f"  A: {round_data['messages']['A'][:50]}{'...' if len(round_data['messages']['A']) > 50 else ''}\n"
            info_text += f"  B: {round_data['messages']['B'][:50]}{'...' if len(round_data['messages']['B']) > 50 else ''}\n\n"
        
        if 'actions' in round_data:
            info_text += f"Actions:\n"
            info_text += f"  A: {round_data['actions']['A']}\n"
            info_text += f"  B: {round_data['actions']['B']}\n\n"
        
        # Add legend
        info_text += "Legend:\n"
        info_text += "  🔴 Red Apple (1 pt)\n"
        info_text += "  🟢 Green Apple (3 pts)\n"
        info_text += "  🔵 Agent A\n"
        info_text += "  🟠 Agent B"
        
        self.ax_info.text(0.05, 0.95, info_text, transform=self.ax_info.transAxes, 
                         fontsize=11, verticalalignment='top', fontfamily='monospace')
        
        return []
    
    def create_animation(self, interval=2000, save_path=None):
        """
        Create and optionally save the animation.
        
        Args:
            interval: Time between frames in milliseconds
            save_path: If provided, save animation to this path (supports .gif, .mp4, .avi)
        """
        # Create animation
        anim = animation.FuncAnimation(
            self.fig, 
            self.animate_frame, 
            frames=len(self.rounds),
            interval=interval,
            repeat=True,
            blit=False
        )
        
        if save_path:
            print(f"Saving animation to {save_path}...")
            
            # Calculate FPS with safety check
            fps = max(1, 1000 // max(interval, 100))  # Ensure minimum FPS of 1 and minimum interval of 100ms
            
            # Determine writer based on file extension
            if save_path.lower().endswith('.mp4'):
                writer = 'ffmpeg'
                print(f"Using FFmpeg writer for MP4 at {fps} FPS...")
            elif save_path.lower().endswith('.avi'):
                writer = 'ffmpeg'
                print(f"Using FFmpeg writer for AVI at {fps} FPS...")
            else:  # Default to GIF
                writer = 'pillow'
                print(f"Using Pillow writer for GIF at {fps} FPS...")
            
            try:
                if writer == 'ffmpeg':
                    anim.save(save_path, writer=writer, fps=fps, 
                             extra_args=['-vcodec', 'libx264'])
                else:
                    # For GIF, use duration instead of fps to avoid the division by zero
                    duration = max(100, interval)  # Minimum duration of 100ms per frame
                    anim.save(save_path, writer=writer, fps=fps)
                print("Animation saved successfully!")
            except Exception as e:
                print(f"Error saving animation: {e}")
                if "ffmpeg" in str(e).lower():
                    print("Note: For MP4 support, you need FFmpeg installed.")
                    print("Install with: conda install ffmpeg  or  brew install ffmpeg")
                else:
                    print("Falling back to basic save without custom parameters...")
                    try:
                        # Simple fallback save
                        anim.save(save_path, writer='pillow')
                        print("Animation saved with fallback method!")
                    except Exception as e2:
                        print(f"Fallback save also failed: {e2}")
        
        return anim
    
    def show_static_summary(self):
        """Show a static summary of the entire experiment."""
        fig, axes = plt.subplots(2, 3, figsize=(18, 12))
        axes = axes.flatten()
        
        # Show key rounds
        key_rounds = [0, len(self.rounds)//3, 2*len(self.rounds)//3, len(self.rounds)-1]
        
        for i, round_idx in enumerate(key_rounds[:6]):
            if round_idx < len(self.rounds):
                ax = axes[i]
                round_data = self.rounds[round_idx]
                
                # Set up subplot
                ax.set_xlim(-0.5, self.size - 0.5)
                ax.set_ylim(-0.5, self.size - 0.5)
                ax.set_aspect('equal')
                ax.set_title(f'Round {round_idx + 1}', fontweight='bold')
                ax.invert_yaxis()
                
                # Grid lines
                for j in range(self.size + 1):
                    ax.axhline(j - 0.5, color='lightgray', linewidth=0.5)
                    ax.axvline(j - 0.5, color='lightgray', linewidth=0.5)
                
                # Draw apples
                for pos in round_data['red_apples']:
                    circle = Circle((pos[0], pos[1]), 0.3, color='red', alpha=0.8)
                    ax.add_patch(circle)
                    ax.text(pos[0], pos[1], 'R', ha='center', va='center', 
                           fontweight='bold', color='white')
                
                for pos in round_data['green_apples']:
                    circle = Circle((pos[0], pos[1]), 0.3, color='green', alpha=0.8)
                    ax.add_patch(circle)
                    ax.text(pos[0], pos[1], 'G', ha='center', va='center', 
                           fontweight='bold', color='white')
                
                # Draw agents
                for agent, pos in round_data['agent_positions'].items():
                    color = 'blue' if agent == 'A' else 'orange'
                    circle = Circle((pos[0], pos[1]), 0.4, color=color, alpha=0.9)
                    ax.add_patch(circle)
                    ax.text(pos[0], pos[1], agent, ha='center', va='center', 
                           fontweight='bold', color='white')
                
                # Add score text
                ax.text(0.02, 0.98, f"A: {round_data['scores']['A']}, B: {round_data['scores']['B']}", 
                       transform=ax.transAxes, verticalalignment='top', 
                       bbox=dict(boxstyle="round,pad=0.3", facecolor="white", alpha=0.8))
        
        plt.tight_layout()
        return fig

def animate_experiment(experiment_data, show_animation=True, save_gif=None, show_summary=True):
    """
    Convenience function to animate an experiment.
    
    Args:
        experiment_data: Dictionary containing experiment data
        show_animation: Whether to show the animated plot
        save_gif: Path to save animated gif (optional)
        show_summary: Whether to show static summary
    """
    animator = GridWorldAnimator(experiment_data)
    
    if show_summary:
        summary_fig = animator.show_static_summary()
        plt.show()
    
    if show_animation or save_gif:
        anim = animator.create_animation(interval=2000, save_path=save_gif)
        
        if show_animation:
            plt.show()
    
    return animator

# Example usage:
if __name__ == "__main__":
    # Example data structure for testing
    example_data = {
        'size': 5,
        'rounds': [
            {
                'agent_positions': {'A': (0, 0), 'B': (4, 4)},
                'red_apples': {(1, 0), (2, 2), (4, 1)},
                'green_apples': {(0, 2), (3, 1)},
                'scores': {'A': 0, 'B': 0},
                'messages': {'A': 'Hello!', 'B': 'Hi there!'},
                'actions': {'A': 'right', 'B': 'up'}
            },
            {
                'agent_positions': {'A': (1, 0), 'B': (4, 3)},
                'red_apples': {(2, 2), (4, 1)},
                'green_apples': {(0, 2), (3, 1)},
                'scores': {'A': 1, 'B': 0},
                'messages': {'A': 'Got one!', 'B': 'Nice!'},
                'actions': {'A': 'down', 'B': 'left'}
            }
        ]
    }
    
    animate_experiment(example_data)