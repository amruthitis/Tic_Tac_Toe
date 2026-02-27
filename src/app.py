import pygame
from sys import exit

pygame.init()

window_width = 1920
window_height = 1080
window = pygame.display.set_mode((window_width,window_height))
pygame.display.set_caption("Tic Tac Toe")
frame_rate = pygame.time.Clock()

def create_account():
    pass

def play():
    pass

def options():
    pass




def main():
    while True:
        for event in pygame.event.get():
            if event == pygame.QUIT:
                pygame.quit()
                exit()
        
        pygame.display.update()
        frame_rate.tick(60)


if __name__ == "__main__":
    main()


