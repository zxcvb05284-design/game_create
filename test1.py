import pygame
import random

pygame.init() #

WIDTH, HEIGHT = 800, 450
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Block Chain System")

clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)

BLOCK_SIZE = 60
GAP = 10
BLOCK_Y = 350
MAX_BLOCKS = 8

COLORS = [
    (230, 70, 70),    # 빨강
    (70, 130, 230),   # 파랑
    (70, 200, 100)    # 초록
]

blocks = []

damage_table = {
    1: 10,
    2: 25,
    3: 50
}

enemy_hp = 500
message = "Click a block"

# 2초마다 블록 생성 이벤트 발생
BLOCK_EVENT = pygame.USEREVENT + 1
pygame.time.set_timer(BLOCK_EVENT, 2000)


# 블록 생성 함수
def create_block():

    if len(blocks) < MAX_BLOCKS:

        blocks.append({
            "color": random.choice(COLORS),
            "x": WIDTH - BLOCK_SIZE - 20,
            "y": BLOCK_Y - 120
        })


# 체인 확인 및 스킬 발동 함수
def use_skill(index):

    global enemy_hp, message

    color = blocks[index]["color"]

    left = index
    right = index

    # 왼쪽의 같은 블록 확인
    while left > 0:
        if blocks[left - 1]["color"] != color:
            break

        left -= 1

    # 오른쪽의 같은 블록 확인
    while right < len(blocks) - 1:
        if blocks[right + 1]["color"] != color:
            break

        right += 1

    # 최대 3체인 제한
    start = max(left, index - 2)
    end = min(start + 3, right + 1)

    chain = end - start

    # 체인에 따른 공격력
    damage = damage_table[chain]

    enemy_hp = max(0, enemy_hp - damage)

    # 사용한 블록 제거
    del blocks[start:end]

    message = f"{chain} Chain! Damage: {damage}"

    print(message)


running = True

while running:

    dt = clock.tick(60) / 1000

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # 2초마다 블록 생성
        elif event.type == BLOCK_EVENT:
            create_block()

        # 마우스 클릭
        elif event.type == pygame.MOUSEBUTTONDOWN:

            if event.button == 1:

                for i, block in enumerate(blocks):

                    rect = pygame.Rect(
                        block["x"],
                        block["y"],
                        BLOCK_SIZE,
                        BLOCK_SIZE
                    )

                    if rect.collidepoint(event.pos):
                        use_skill(i)
                        break

    screen.fill((30, 30, 40))

    # 블록 이동 및 출력
    for i, block in enumerate(blocks):

        target_x = (
            WIDTH - 20 - BLOCK_SIZE
            - (len(blocks) - 1 - i)
            * (BLOCK_SIZE + GAP)
        )

        # 부드러운 이동 및 낙하
        block["x"] += (
            target_x - block["x"]
        ) * min(1, dt * 12)

        block["y"] += (
            BLOCK_Y - block["y"]
        ) * min(1, dt * 12)

        pygame.draw.rect(
            screen,
            block["color"],
            (
                block["x"],
                block["y"],
                BLOCK_SIZE,
                BLOCK_SIZE
            ),
            border_radius=8
        )

    # 적 체력 출력
    hp_text = font.render(
        f"Enemy HP: {enemy_hp}",
        True,
        (255, 255, 255)
    )

    screen.blit(hp_text, (20, 20))

    # 체력 바
    pygame.draw.rect(
        screen, (80, 80, 80),
        (20, 60, 400, 20)
    )

    pygame.draw.rect(
        screen, (220, 60, 60),
        (20, 60, 400 * enemy_hp / 500, 20)
    )

    # 스킬 사용 결과 출력
    skill_text = font.render(
        message,
        True,
        (255, 255, 255)
    )

    screen.blit(skill_text, (20, 110))

    pygame.display.flip()

pygame.quit()

