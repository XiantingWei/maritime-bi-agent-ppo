# Bi-agent PPO for secure maritime relay networks

[中文说明](README.zh-CN.md) · [Check the statistics](verify.py) · [Simulation data](data/)

Does splitting mobility and transmission decisions help under matched training settings? A mobile unmanned surface vehicle acts as a half-duplex amplify-and-forward relay between an offshore base station and two maritime users. BA-SPO uses two PPO actor–critic pairs with shared rewards to control motion and transmission.

![Simulation results](results.png)

## Findings

| Matched Monte Carlo settings | Mean sum ASC (bit/s/Hz) | Sample SD |
|---|---:|---:|
| Joint-action PPO | 5.9262 | 0.2468 |
| BA-SPO | 6.1920 | 0.2423 |

BA-SPO achieved a **4.49% higher sample mean** under the matched Monte Carlo (MC) settings. ASC denotes achievable secrecy capacity. The left panel pairs the same training seed. The right panel compares BA-SPO configurations with multiple update and action-processing differences.

- [MC episode results](data/mc_test.csv) contain two policies × three seeds × 50 common test scenarios. Average each seed first, then compute the mean and sample standard deviation across seeds.
- [Configuration results](data/configurations.csv) give each selected checkpoint and test ASC.
- [Training curves](data/training.csv) contain 1,200 episodes per seed and configuration.

Related manuscript — *Bi-Agent PPO for Joint Mobility and Transmission Control in Secure Maritime AF Relay Networks*.

## Run the analysis

This companion includes archived results and analysis scripts. From this folder, use Python 3.10+ to check the statistics without training or external services. Matplotlib is only needed to regenerate the figure.

~~~bash
python verify.py
python -m pip install matplotlib
python plot.py
~~~
