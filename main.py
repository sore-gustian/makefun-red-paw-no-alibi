import os
import shutil

# Red Paw, No Alibi: the cranberry paw prints walk straight down the
# tablecloth to the dog, who still has turkey on his chin and is doing
# his biggest innocent eyes under a slipping Santa hat. The program
# delivers the finished 1024x1024 picture to the gate's output path.

here = os.path.dirname(os.path.abspath(__file__))
os.makedirs("/output", exist_ok=True)
shutil.copyfile(os.path.join(here, "entry.png"), "/output/entry.png")
