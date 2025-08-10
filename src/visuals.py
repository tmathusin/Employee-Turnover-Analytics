import os
import matplotlib.pyplot as plt
REPORTS_DIR = None
def set_reports_dir(path:str):
    global REPORTS_DIR
    REPORTS_DIR = path
    os.makedirs(REPORTS_DIR, exist_ok=True)
def savefig(name):
    if REPORTS_DIR is None:
        return
    plt.tight_layout()
    plt.savefig(os.path.join(REPORTS_DIR, name), dpi=150)
