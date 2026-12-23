for bulls in range(0, 100 // 10 + 1):
    for cows in range(0, 100 // 5 + 1):
        for calves in range(0, int(100 / 0.5) + 1):
            if bulls + cows + calves >= 1 and 10 * bulls + 5 * cows + 0.5 * calves == 100:
                print(f"Быков: {bulls}, коров: {cows}, телят: {calves}")
