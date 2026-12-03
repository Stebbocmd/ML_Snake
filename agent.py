import numpy as np
from game import Q_Learning_Snake, CELL
import random
import torch
from collections import deque
from model_torch import Linear_QNet, QTrainer
from plot import plot

MAX_MEMORY = 100_000
BATCH_SIZE = 1000
LR = 0.001


class Agent:

    def __init__(self):
        self.n_games = 0
        self.epsilon= 0 # Randomness rate
        self.gamma = 0.9 # Parameters of Q learning function
        self.memory = deque(maxlen=MAX_MEMORY)
        self.model = Linear_QNet(11,256,3)
        self.trainer = QTrainer(self.model,lr=LR,gamma = self.gamma)

    def remember(self,state,action,reward,next_state,done):
        self.memory.append((state,action,reward,next_state,done))

    def train_short_memory(self,state,action,reward,next_state,done) :
        self.trainer.train_step(state,action,reward,next_state,done)

    def train_long_memory(self):
        if len(self.memory) > BATCH_SIZE:
            sample = random.sample(self.memory,BATCH_SIZE)
        else: sample=self.memory
        states, actions, rewards, next_states, dones = zip(*sample)
        self.trainer.train_step(states,actions,rewards,next_states,dones)

    def get_action(self,state):
        self.epsilon = 80 - self.n_games
        final_move = [0,0,0]
        if random.randint(0,200) < self.epsilon:
            move = random.randint(0,2)
            final_move[move] = 1
        else: 
            state0 = torch.tensor(state,dtype=torch.float)
            prediction = self.model(state0)
            move = torch.argmax(prediction).item()
            final_move[move] = 1
        return final_move
    
    def get_state(self, game):
        x, y = game.head_x, game.head_y

        point_r = (x + CELL, y)
        point_d = (x, y + CELL)
        point_l = (x - CELL, y)
        point_u = (x, y - CELL)

        dir_r = (game.dx == CELL)
        dir_d = (game.dy == CELL)
        dir_l = (game.dx == -CELL)
        dir_u = (game.dy == -CELL)

        directions = [(CELL, 0), (0, CELL), (-CELL, 0), (0, -CELL)]
        points = [point_r, point_d, point_l, point_u]
        idx = directions.index((game.dx, game.dy))

        danger_straight = game.is_collision(points[idx])
        danger_right = game.is_collision(points[(idx + 1) % 4])
        danger_left = game.is_collision(points[(idx - 1) % 4])

        food_l = (game.food[0] < x)
        food_r = (game.food[0] > x)
        food_u = (game.food[1] < y)
        food_d = (game.food[1] > y)

        state = [
            danger_straight,danger_right,danger_left,
            dir_l,dir_r,dir_u,dir_d,
            food_l,food_r,food_u,food_d,
        ]

        return np.array(state, dtype=int)

def train():
    plot_scores = []
    plot_mean_scores = []
    total_score = 0
    record = 0
    agent = Agent()
    game = Q_Learning_Snake()
    while True:
        state_old = agent.get_state(game)
        final_move = agent.get_action(state_old)
        reward,done,score = game.play_step(final_move)
        state_new = agent.get_state(game)
        agent.train_short_memory(state_old,final_move,reward,state_new,done)
        agent.remember(state_old,final_move,reward,state_new,done)
        if done:
            game.reset()
            agent.n_games += 1
            agent.train_long_memory()
            if score > record:
                record = score
                agent.model.save()
            print("Game",agent.n_games,"Score",score,"Record:",record)
            plot_scores.append(score)
            total_score += score
            plot_mean_scores.append(total_score / agent.n_games)
            plot(plot_scores,plot_mean_scores)

if __name__ == "__main__":
    train()
