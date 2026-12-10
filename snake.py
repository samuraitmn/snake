
import random
import pygame

# Константы игрового поля
SCREEN_WIDTH = 640
SCREEN_HEIGHT = 480
GRID_SIZE = 20

GRID_WIDTH = SCREEN_WIDTH // GRID_SIZE
GRID_HEIGHT = SCREEN_HEIGHT // GRID_SIZE

# Цвета
BOARD_BACKGROUND_COLOR = (0, 0, 0)
BORDER_COLOR = (93, 216, 228)
APPLE_COLOR = (255, 0, 0)
SNAKE_COLOR = (0, 255, 0)

# Направления движения
UP = (0, -GRID_SIZE)
DOWN = (0, GRID_SIZE)
LEFT = (-GRID_SIZE, 0)
RIGHT = (GRID_SIZE, 0)

# Скорость игры
SPEED = 10

# Инициализация Pygame
pygame.init()

screen = pygame.display.set_mode(
    (SCREEN_WIDTH, SCREEN_HEIGHT)
)

pygame.display.set_caption('Изгиб Питона')

clock = pygame.time.Clock()


class GameObject:
    """Базовый класс игровых объектов."""

    def __init__(
        self,
        position=(
            SCREEN_WIDTH // 2,
            SCREEN_HEIGHT // 2
        ),
        body_color=None
    ):
        """Инициализирует позицию и цвет объекта."""
        self.position = position
        self.body_color = body_color

    def draw(self):
        """Метод отрисовки объекта."""
        pass


class Apple(GameObject):
    """Класс яблока."""

    def __init__(self):
        """Создаёт яблоко и задаёт ему случайную позицию."""
        super().__init__(body_color=APPLE_COLOR)
        self.randomize_position()

    def randomize_position(self):
        """Перемещает яблоко в случайную клетку поля."""
        self.position = (
            random.randrange(0, SCREEN_WIDTH, GRID_SIZE),
            random.randrange(0, SCREEN_HEIGHT, GRID_SIZE)
        )

    def draw(self):
        """Отрисовывает яблоко на игровом поле."""
        rect = pygame.Rect(
            self.position,
            (GRID_SIZE, GRID_SIZE)
        )
        pygame.draw.rect(screen, self.body_color, rect)


class Snake(GameObject):
    """Класс змейки."""

    def __init__(self):
        """Инициализирует начальное состояние змейки."""
        super().__init__(body_color=SNAKE_COLOR)

        self.positions = [
            (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
        ]

        self.length = 1
        self.direction = RIGHT
        self.next_direction = None
        self.last_position = None

    def get_head_position(self):
        """Возвращает координаты головы змейки."""
        return self.positions[0]

    def update_direction(self):
        """Обновляет направление движения змейки."""
        if self.next_direction is not None:
            self.direction = self.next_direction
            self.next_direction = None

    def move(self):
        """Перемещает змейку на одну клетку."""
        head_x, head_y = self.get_head_position()
        dx, dy = self.direction

        new_head = (
            (head_x + dx) % SCREEN_WIDTH,
            (head_y + dy) % SCREEN_HEIGHT
        )

        self.positions.insert(0, new_head)

        self.last_position = self.positions[-1]

        if len(self.positions) > self.length:
            self.positions.pop()

    def draw(self):
        """Отрисовывает змейку и стирает её предыдущий хвост."""
        for position in self.positions:
            rect = pygame.Rect(
                position,
                (GRID_SIZE, GRID_SIZE)
            )
            pygame.draw.rect(screen, self.body_color, rect)

        if self.last_position is not None:
            last_rect = pygame.Rect(
                self.last_position,
                (GRID_SIZE, GRID_SIZE)
            )
            pygame.draw.rect(
                screen,
                BOARD_BACKGROUND_COLOR,
                last_rect
            )

    def reset(self):
        """Возвращает змейку в начальное состояние."""
        self.positions = [
            (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
        ]

        self.length = 1
        self.direction = RIGHT
        self.next_direction = None
        self.last_position = None


def handle_keys(game_object):
    """Обрабатывает нажатия клавиш управления."""
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit

        elif event.type == pygame.KEYDOWN:

            if event.key == pygame.K_UP:
                if game_object.direction != DOWN:
                    game_object.next_direction = UP

            elif event.key == pygame.K_DOWN:
                if game_object.direction != UP:
                    game_object.next_direction = DOWN

            elif event.key == pygame.K_LEFT:
                if game_object.direction != RIGHT:
                    game_object.next_direction = LEFT

            elif event.key == pygame.K_RIGHT:
                if game_object.direction != LEFT:
                    game_object.next_direction = RIGHT


def main():
    """Запускает основной игровой цикл."""
    snake = Snake()
    apple = Apple()

    while True:
        clock.tick(SPEED)

        handle_keys(snake)

        snake.update_direction()
        snake.move()

        # Проверяем, съела ли змейка яблоко.
        if snake.get_head_position() == apple.position:
            snake.length += 1

            apple.randomize_position()

            while apple.position in snake.positions:
                apple.randomize_position()

        # Проверяем столкновение змейки с самой собой.
        if snake.get_head_position() in snake.positions[1:]:
            snake.reset()

        # Отрисовываем игровые объекты.
        screen.fill(BOARD_BACKGROUND_COLOR)

        apple.draw()
        snake.draw()

        pygame.display.update()


if __name__ == '__main__':
    main()
