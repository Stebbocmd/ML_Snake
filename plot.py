import matplotlib.pyplot as plt

plt.ion()

def plot(scores,mean_scores):
    plt.clf()
    plt.title("Training: ")
    plt.xlabel("Number of games"), plt.ylabel("Score")
    plt.plot(scores,label="Score")
    plt.plot(mean_scores,label="Mean Score")
    plt.ylim(ymin=0)
    plt.legend()
    plt.show(block=False)
    plt.pause(0.1)