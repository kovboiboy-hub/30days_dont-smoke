import datetime

class NeuralNetwork:
    def __init__(self):
        # В будущем здесь будет инициализация API-ключей или сессий
        pass

    def get_advice(self, user_data, message_type="daily"):
        if not user_data:
            return "Нет данных о пользователе."

        name, cigarettes_per_day, start_date = user_data[1], user_data[2], user_data[3]
        
        # Определяем день марафона
        start_dt = datetime.datetime.strptime(start_date, '%Y-%m-%d')
        days_passed = (datetime.datetime.now() - start_dt).days + 1

        # ЛОГИКА ВЫБОРА МОДЕЛИ:
        
        # 1. Если это режим ПАНИКИ (хочется курить прямо сейчас)
        # Мы используем Claude 4.5 Thinking (эмпатия и успокоение)
        if message_type == "panic":
            return self._get_claude_response(name, days_passed)

        # 2. Если это ежедневный план или анализ срывов
        # Мы используем OpenAI o3 (глубокое рассуждение и стратегия)
        else:
            return self._get_o3_strategy(name, cigarettes_per_day, days_passed)

    def _get_o3_strategy(self, name, cigarettes, day):
        # Это логика для модели OpenAI o3
        # Она "думает" над твоим прогрессом.
        advice = (
            f"🤖 [Mode: OpenAI o3 - Стратег]\n"
            f"Привет, {name}! Сегодня твой {day}-й день из 30.\n"
            f"Анализ: Твоя норма была {cigarettes} сиг/день. "
            f"Сегодня цель: снизить до {max(0, cigarettes - (day * 2))}. \n"
            f"Совет: Если тяга усилится, используй команду /music для прослушивания антистресс-трека (Suno AI)."
        )
        return advice

    def _get_claude_response(self, name, day):
        # Это логика для модели Claude 4.5 Thinking
        # Она нужна для психологической поддержки.
        return (
            f"🧠 [Mode: Claude 4.5 - Поддержка]\n"
            f"{name}, замри. Сделай глубокий вдох. \n"
            f"Ты на {day}-м дне, и твой мозг сейчас пытается тебя обмануть. "
            f"Тяга длится всего 5-10 минут. Давай переключим внимание?\n"
            f"Посмотри, как выглядят твои легкие сегодня — введи команду /photo "
            f"и выбери Midjourney, чтобы увидеть свой прогресс визуально!"
        )
