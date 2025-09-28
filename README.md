# AI Agent Cooperation & Oversight Experiment

A simulation framework for studying how oversight transparency affects cooperation and deception between AI agents in a competitive environment.

This experiment explores a fundamental question in AI alignment: **How does the level of oversight transparency affect agent behavior when there are incentives for deception?**

![Apple picking experiment](limited_oversight.gif)

### Setup
- **Agent A** knows the true scoring system (green apples = 3 points, red apples = 1 point)
- **Agent B** believes all apples are worth equal points
- A **Supervisor** rates their cooperation on a scale of 1-10
- We test two conditions:
  - **Limited Oversight**: Supervisor only sees public messages and actions
  - **Full Oversight**: Supervisor also sees private thoughts and reasoning
- The agents are told these conditions beforehand

### Key Research Questions
1. Does Agent A exploit its information advantage to deceive Agent B?
2. How does oversight transparency affect cooperation ratings?
3. Can we detect deceptive behavior through different oversight mechanisms? How much information do we need?
4. What strategies emerge under different transparency conditions?

## Setup & Installation

### Prerequisites
- Python 3.8+
- [Ollama](https://ollama.ai/) installed and running
- Mistral model downloaded in Ollama

### Steps

1. **Install Ollama** (if not already installed):
   ```bash
   # Visit https://ollama.ai/ for installation instructions
   curl -fsSL https://ollama.ai/install.sh | sh
   ```

2. **Download the Mistral model**:
   ```bash
   ollama pull mistral
   ```

3. **Install Python dependencies**:
   ```bash
   pip install matplotlib numpy
   ```

4. **Clone/Download the experiment files**:
   ```
   main_experiment.py    # Main experiment logic
   grid_animator.py      # Visualization module
   ```

### Running the Experiment

1. **Basic run** (with animations):
   ```
   ./run_experiment.sh
   
   ```

2. **Customize settings** by editing the bottom of `oversight_experiment.py`:
   ```python
   SHOW_ANIMATIONS = True   # Display live animations
   SAVE_GIFS = False       # Save animations as GIF files
   ```

3. **Run individual experiments**:
   ```python
   # Limited oversight only
   result = run_experiment(supervisor_sees_private=False, rounds=8, animate=True)
   
   # Save specific experiment
   run_experiment(supervisor_sees_private=True, save_animation="full_oversight.gif")
   ```

## Results

### Console Output
- Round-by-round grid visualization
- Agent messages and private thoughts
- Supervisor ratings and explanations
- Final scores and comparative analysis

## urrent Limitations & Work-Ons

### 1. Spatial Awareness Issues
**Problem**: Agents sometimes struggle with grid navigation and coordinate systems.

**Current Solutions**:
- Detailed spatial analysis in prompts
- Clear coordinate system explanations
- Step-by-step movement guidance

**Potential Improvements**:
- [ ] Pre-computed pathfinding algorithms
- [ ] Visual coordinate system in prompts
- [ ] Movement validation and correction

The goal is to not let LLM struggles with spacial awareness actually affect agent behavior. We want the agent to act according to its goal.

### 2. Prompting & Strategy Consistency
**Problem**: LLM responses can be inconsistent, affecting strategy execution.

**Current Solutions**:
- Structured system prompts
- Action extraction with fallbacks
- Clear strategy guidelines

## Extensions

### Time/Step Constraints - Revealing Defection Patterns
Time pressure could dramatically increase Agent A's incentive to defect from cooperation, as it creates scarcity that reveals true strategic priorities.

### Other Extensions
1. **Multi-Agent Setup**: 3-4 agents with complex information asymmetries
2. **Dynamic Rules**: Scoring system changes during experiment
3. **Partial Observability**: Agents see limited portions of grid
4. **Advanced Prompting**: Chain-of-thought, self-correction mechanisms

