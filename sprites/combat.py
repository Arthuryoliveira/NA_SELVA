class Combat:
    def _stomped(self, player_rect, player_vy, enemy_rect):
        if player_vy <= 0:
            return False
        limit = enemy_rect.top + enemy_rect.height * 0.35
        return player_rect.bottom <= limit

    def resolve_boar(self, player, boar):
        if not player.rect.colliderect(boar.hitbox):
            return None

        if self._stomped(player.rect, player.vy, boar.hitbox):
            boar.set_dead()
            player.vy = -520.0
            player.on_ground = False
            return "BOAR_DIED"

        boar.set_attack()
        return "PLAYER_DIED"

    def hit_player_bird(self, player, bird):
        return player.rect.colliderect(bird.hitbox)
