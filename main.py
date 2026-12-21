import array
import math
import random
import pygame

# --- НАСТРОЙКИ ---
FPS = 60
PANEL_BG = (242, 245, 249)
PANEL_LINE = (205, 213, 225)
TEXT_MAIN = (24, 28, 38)
TEXT_MUTED = (96, 106, 122)
OUTLINE = (16, 19, 25)

SPRITE_RES = 64
SPRITE_SCALE = 2.5

WORLD_W = 2480
WORLD_H = 1960
WALL_THICKNESS = 48
CAMERA_ZOOM = 0.70

HIP_MOVE_SPEED = 245.0
ADS_MOVE_SPEED = 130.0
HIP_TURN_SPEED = 16.5
ADS_TURN_SPEED = 10.5

BULLET_SPEED = 1180.0
DRY_FIRE_COOLDOWN = 0.22

HIP_MOVE_SPREAD = 0.115
ADS_MOVE_SPREAD = 0.028

HIP_RECOIL_MAX = 0.240
HIP_RECOIL_STEP = 0.028
HIP_RECOIL_DECAY = 0.26

ADS_RECOIL_MAX = 0.062
ADS_RECOIL_STEP = 0.008
ADS_RECOIL_DECAY = 0.36

MG_SUSTAIN_SPREAD_MAX = 0.24
MG_SUSTAIN_SPREAD_RATE = 0.17
MG_SUSTAIN_SPREAD_DECAY = 0.19

MAX_RICOCHETS = 2
RICOCHET_SPEED_MULT = 0.72
CRATE_PENETRATION_CHANCE = 0.62
CRATE_PENETRATION_MULT = 0.78
COVER_HOLE_PASSTHROUGH_CHANCE = 0.56
BULLET_WALL_DAMAGE = 26.0

MAX_HP = 100.0
MEDKIT_HEAL = 40.0
TARGET_WAVES = 10

# --- АНТИ-АБУЗ: АРТУДАР ЗА ПРИЖАТИЕ К СТЕНЕ ---
WALL_HUG_DIST = 26.0
WALL_HUG_GRACE_TIME = 1.5
ARTY_DELAY = 1.15
ARTY_COOLDOWN = 2.8
ARTY_RADIUS = 175.0
ARTY_DAMAGE = 58.0

# --- СЕРАЯ БРОНЯ И УКЛОНЕНИЕ ---
MAX_ARMOR_CHARGES = 3
ARMOR_DAMAGE_REDUCTION = 0.70
DODGE_CHANCE = 0.02
DODGE_INVULN_DURATION = 0.32

# --- ЛУТ С ДРОНОВ ---
AMMO_DROP_CHANCE = 0.40
PLATE_DROP_CHANCE = 0.20
MEDKIT_DROP_CHANCE = 0.05
LOOT_PICKUP_RADIUS = 48.0
LOOT_LIFETIME = 7.0

# --- РЫВОК И ОТКАТ ---
SURGE_DURATION = 1.6
SURGE_SPEED_MULT = 1.26
SURGE_FIRE_MULT = 1.22
RECOVERY_DURATION = 2.2
RECOVERY_SPEED_MULT = 0.78
RECOVERY_FIRE_MULT = 0.82

# --- КАРТЫ ---
MAP_ORDER = ("yard", "desert", "forest", "winter", "bridge", "garage_yard")
MAP_META = {
    "yard": {"name": "ДВОР", "bg": (74, 78, 82), "wall": (118, 122, 128)},
    "desert": {"name": "ПУСТЫНЯ", "bg": (196, 166, 114), "wall": (158, 124, 78)},
    "forest": {"name": "ЛЕС", "bg": (46, 78, 52), "wall": (88, 66, 44)},
    "winter": {"name": "ЗИМА", "bg": (214, 226, 238), "wall": (156, 174, 194)},
    "bridge": {"name": "МОСТ", "bg": (64, 88, 108), "wall": (116, 126, 138)},
    "garage_yard": {"name": "ГАРАЖИ", "bg": (68, 72, 78), "wall": (106, 112, 122)},
}

# --- ОРУЖИЕ ---
WEAPONS = {
    "rifle": {
        "name": "АВТОМАТ",
        "mag_size": 30,
        "reserve_start": 90,
        "fire_interval": 0.105,
        "reload_time": 1.65,
        "damage": 24.0,
        "pellets": 1,
        "hip_spread": 0.115,
        "ads_spread": 0.034,
        "auto": True,
        "speed_mult": 1.0,
        "lock_delay": 0.30,
        "volume": 0.65,
    },
    "shotgun": {
        "name": "ДРОБОВИК",
        "mag_size": 7,
        "reserve_start": 28,
        "fire_interval": 0.40,
        "reload_time": 1.85,
        "damage": 18.0,
        "pellets": 7,
        "hip_spread": 0.17,
        "ads_spread": 0.085,
        "auto": True,
        "speed_mult": 0.94,
        "lock_delay": 0.40,
        "volume": 0.95,
    },
    "pistol": {
        "name": "ПИСТОЛЕТ",
        "mag_size": 15,
        "reserve_start": 60,
        "fire_interval": 0.26,
        "reload_time": 1.15,
        "damage": 32.0,
        "pellets": 1,
        "hip_spread": 0.052,
        "ads_spread": 0.014,
        "auto": True,
        "speed_mult": 1.14,
        "lock_delay": 0.20,
        "volume": 0.50,
    },
    "mg": {
        "name": "ПУЛЕМЁТ",
        "mag_size": 90,
        "reserve_start": 180,
        "fire_interval": 0.056,
        "reload_time": 2.65,
        "damage": 22.0,
        "pellets": 1,
        "hip_spread": 0.19,
        "ads_spread": 0.078,
        "auto": True,
        "speed_mult": 0.86,
        "lock_delay": 0.26,
        "volume": 0.88,
    },
}
WEAPON_ORDER = ("rifle", "shotgun", "pistol", "mg")
WEAPON_KEYS = (pygame.K_1, pygame.K_2, pygame.K_3, pygame.K_4)

# --- РАЦИЯ ---
RADIO_THROW_SPEED = 780.0
RADIO_DRAG = 4.2
RADIO_HIT_RADIUS = 30.0
RADIO_PICKUP_RADIUS = 46.0
RADIO_AUTO_THROW_CHANCE = 0.10
RADIO_AUTO_THROW_RANGE = 640.0
RADIO_AUTO_THROW_COOLDOWN = 2.4

# --- ДРОНЫ И ОСКОЛКИ ---
WAVE_CLEAR_DELAY = 1.6
MAX_ACTIVE_DRONES = 3
DRONE_HP = 78.0
DRONE_HIT_RADIUS = 22.0
DRONE_CRUISE_SPEED = 455.0
DRONE_ORBIT_SPEED = 420.0
DRONE_DIVE_TRIGGER_DIST = 260.0
DRONE_DIVE_SPEED = 1020.0
DRONE_DIVE_MAX_DIST = 460.0
DRONE_DETONATE_RADIUS = 115.0
DRONE_BLAST_DAMAGE = 70.0
DRONE_WAVE_SPEED_STEP = 0.16
DRONE_BUZZ_MAX_DIST = 980.0
DRONE_DODGE_RADIUS = 135.0
DRONE_DODGE_COOLDOWN = 0.42

SHRAPNEL_COUNT = 8
SHRAPNEL_SPEED_MIN = 490.0
SHRAPNEL_SPEED_MAX = 810.0
SHRAPNEL_DAMAGE = 32.0
SHRAPNEL_RICOCHETS = 1

MAX_SHRAPNEL = 64
MAX_BLASTS = 10
MAX_HOLES = 60
MAX_BLOOD_POOLS = 60
MAX_POPUPS = 28
LAG_THRESHOLD_MS = 25.0


def wave_drone_cap(wave_num: int) -> int:
    if wave_num >= 8:
        return 3
    if wave_num >= 4:
        return 2
    return 1


def safe_font(size: int, bold: bool = False) -> pygame.font.Font:
    try:
        font = pygame.font.SysFont("monospace", size, bold=bold)
        if font is not None:
            return font
    except Exception:
        pass
    return pygame.font.Font(None, size + 4)


def safe_normalize(v: pygame.Vector2, fallback: pygame.Vector2 | None = None) -> pygame.Vector2:
    if v.length_squared() > 1e-8:
        return v.normalize()
    if fallback is not None and fallback.length_squared() > 1e-8:
        return fallback.normalize()
    return pygame.Vector2(1.0, 0.0)


def point_segment_dist_sq(p: pygame.Vector2, a: pygame.Vector2, b: pygame.Vector2) -> float:
    ab = b - a
    len2 = ab.length_squared()
    if len2 <= 1e-8:
        return (p - a).length_squared()
    t = max(0.0, min(1.0, (p - a).dot(ab) / len2))
    proj = a + ab * t
    return (p - proj).length_squared()


def normalize_angle(a: float) -> float:
    return (a + math.pi) % (2.0 * math.pi) - math.pi


def world_to_screen(pt: pygame.Vector2, cam: pygame.Vector2) -> pygame.Vector2:
    return pygame.Vector2((pt.x - cam.x) * CAMERA_ZOOM, (pt.y - cam.y) * CAMERA_ZOOM)


def rect_to_screen(rect: pygame.Rect, cam: pygame.Vector2) -> pygame.Rect:
    return pygame.Rect(
        int(round((rect.x - cam.x) * CAMERA_ZOOM)),
        int(round((rect.y - cam.y) * CAMERA_ZOOM)),
        max(1, int(round(rect.w * CAMERA_ZOOM))),
        max(1, int(round(rect.h * CAMERA_ZOOM))),
    )


class SoundBank:
    def __init__(self) -> None:
        self.enabled = False
        self.fire_sounds: dict[str, pygame.mixer.Sound] = {}
        self.dry_fire: pygame.mixer.Sound | None = None
        self.explosion: pygame.mixer.Sound | None = None
        self.arty_incoming: pygame.mixer.Sound | None = None
        self.arty_impact: pygame.mixer.Sound | None = None
        self.hurt: pygame.mixer.Sound | None = None
        self.armor_hit: pygame.mixer.Sound | None = None
        self.victory_snd: pygame.mixer.Sound | None = None
        self.buzz: pygame.mixer.Sound | None = None
        self.buzz_channel: pygame.mixer.Channel | None = None
        self.current_buzz_vol = 0.0
        self.music: pygame.mixer.Sound | None = None
        self.music_channel: pygame.mixer.Channel | None = None
        self._init_audio()

    def _make_sound(self, samples: array.array) -> pygame.mixer.Sound:
        return pygame.mixer.Sound(buffer=samples.tobytes())

    def _synth_shot(
        self,
        sr: int,
        rng: random.Random,
        duration: float,
        decay: float,
        base_freq: float,
        lp_mix: float,
        punch_amp: float,
        crack_amp: float,
    ) -> pygame.mixer.Sound:
        length = int(sr * duration)
        buf = array.array("h")
        prev = 0.0
        for i in range(length):
            t = i / sr
            env = math.exp(-t * decay)
            noise = rng.uniform(-1.0, 1.0)
            lp = lp_mix * noise + (1.0 - lp_mix) * prev
            prev = lp
            punch = math.sin(2.0 * math.pi * (base_freq * math.exp(-t * 28.0)) * t) * punch_amp
            crack = math.sin(2.0 * math.pi * (base_freq * 4.2 * math.exp(-t * 55.0)) * t) * crack_amp * math.exp(-t * 60.0)
            val = max(-1.0, min(1.0, (lp * 0.78 + punch + crack) * env))
            buf.append(int(val * 32767))
        return self._make_sound(buf)

    def _init_audio(self) -> None:
        try:
            if not pygame.mixer.get_init():
                pygame.mixer.init(frequency=22050, size=-16, channels=1, buffer=512)
            sr = 22050
            rng = random.Random(42)

            self.fire_sounds = {
                "rifle": self._synth_shot(sr, rng, 0.11, 48.0, 185.0, 0.36, 0.55, 0.35),
                "shotgun": self._synth_shot(sr, rng, 0.24, 18.0, 105.0, 0.22, 0.92, 0.20),
                "pistol": self._synth_shot(sr, rng, 0.08, 66.0, 290.0, 0.52, 0.36, 0.58),
                "mg": self._synth_shot(sr, rng, 0.11, 44.0, 132.0, 0.28, 0.88, 0.42),
            }

            df_buf = array.array("h")
            for i in range(int(sr * 0.045)):
                t = i / sr
                env = math.exp(-t * 140.0)
                click = (
                    0.65 * math.sin(2.0 * math.pi * 2450.0 * t)
                    + 0.35 * math.sin(2.0 * math.pi * 4120.0 * t)
                    + 0.25 * rng.uniform(-1.0, 1.0)
                )
                df_buf.append(int(max(-1.0, min(1.0, click * env * 0.7)) * 32767))
            self.dry_fire = self._make_sound(df_buf)

            exp_buf = array.array("h")
            lp_exp = 0.0
            for i in range(int(sr * 0.55)):
                t = i / sr
                env = math.exp(-t * 7.5)
                noise = rng.uniform(-1.0, 1.0)
                lp_exp = (0.14 if t < 0.18 else 0.06) * noise + (0.86 if t < 0.18 else 0.94) * lp_exp
                boom = math.sin(2.0 * math.pi * (78.0 * math.exp(-t * 14.0)) * t) * 0.85
                exp_buf.append(int(max(-1.0, min(1.0, (lp_exp * 1.15 + boom) * env * 0.95)) * 32767))
            self.explosion = self._make_sound(exp_buf)

            whistle_buf = array.array("h")
            phase = 0.0
            dur_w = 1.05
            for i in range(int(sr * dur_w)):
                t = i / sr
                u = t / dur_w
                freq = 1650.0 * ((1.0 - u) ** 1.35) + 280.0
                phase += 2.0 * math.pi * freq / sr
                env = math.sin(min(1.0, u * 4.0) * math.pi * 0.5) * (0.35 + 0.65 * u)
                sig = math.sin(phase) * 0.65 + rng.uniform(-1.0, 1.0) * 0.18 * u
                whistle_buf.append(int(max(-1.0, min(1.0, sig * env * 0.75)) * 32767))
            self.arty_incoming = self._make_sound(whistle_buf)

            arty_buf = array.array("h")
            lp_a = 0.0
            for i in range(int(sr * 1.1)):
                t = i / sr
                env = math.exp(-t * 4.2)
                noise = rng.uniform(-1.0, 1.0)
                lp_a = 0.12 * noise + 0.88 * lp_a
                sub = math.sin(2.0 * math.pi * (56.0 * math.exp(-t * 6.5)) * t) * 0.95
                crackle = rng.uniform(-1.0, 1.0) * math.exp(-t * 11.0) * 0.45
                arty_buf.append(int(max(-1.0, min(1.0, (lp_a * 1.2 + sub + crackle) * env)) * 32767))
            self.arty_impact = self._make_sound(arty_buf)

            hurt_buf = array.array("h")
            for i in range(int(sr * 0.28)):
                t = i / sr
                env = math.sin(min(1.0, t / 0.03) * math.pi * 0.5) * math.exp(-t * 6.5)
                f0 = (560.0 - 240.0 * (t / 0.28)) * (1.0 + 0.06 * math.sin(2.0 * math.pi * 28.0 * t))
                wave = 0.55 * math.sin(2.0 * math.pi * f0 * t) + 0.25 * math.sin(2.0 * math.pi * f0 * 1.98 * t)
                hurt_buf.append(int(max(-1.0, min(1.0, wave * env * 0.8)) * 32767))
            self.hurt = self._make_sound(hurt_buf)

            arm_buf = array.array("h")
            for i in range(int(sr * 0.12)):
                t = i / sr
                env = math.exp(-t * 36.0)
                clang = math.sin(2.0 * math.pi * 1120.0 * t) * 0.55 + math.sin(2.0 * math.pi * 1680.0 * t) * 0.35
                arm_buf.append(int(max(-1.0, min(1.0, clang * env * 0.7)) * 32767))
            self.armor_hit = self._make_sound(arm_buf)

            v_buf = array.array("h")
            notes = (523.25, 659.25, 783.99, 1046.5)
            for i in range(int(sr * 0.75)):
                t = i / sr
                idx = min(3, int(t / 0.17))
                nt = t - idx * 0.17
                env = math.exp(-nt * 4.5)
                tone = math.sin(2.0 * math.pi * notes[idx] * t) + 0.35 * math.sin(2.0 * math.pi * notes[idx] * 0.5 * t)
                v_buf.append(int(max(-1.0, min(1.0, tone * env * 0.45)) * 32767))
            self.victory_snd = self._make_sound(v_buf)

            buzz_buf = array.array("h")
            for i in range(sr * 2):
                t = i / sr
                mod = 0.78 + 0.22 * math.sin(2.0 * math.pi * 6.5 * t)
                hum = (
                    0.55 * math.sin(2.0 * math.pi * 118.0 * t)
                    + 0.28 * math.sin(2.0 * math.pi * 236.0 * t + 0.4)
                    + 0.14 * math.sin(2.0 * math.pi * 354.0 * t)
                )
                buzz_buf.append(int(max(-1.0, min(1.0, hum * mod * 0.48)) * 32767))
            self.buzz = self._make_sound(buzz_buf)
            self.buzz_channel = pygame.mixer.Channel(7)

            m_buf = array.array("h")
            bass_seq = (55.0, 55.0, 65.41, 73.42, 55.0, 55.0, 82.41, 73.42)
            arp_seq = (220.0, 261.63, 329.63, 392.0, 329.63, 261.63, 293.66, 349.23)
            for i in range(sr * 8):
                t = i / sr
                step = int(t) % len(bass_seq)
                local_t = t % 1.0
                bass = math.sin(2.0 * math.pi * bass_seq[step] * t) * 0.34 * math.exp(-local_t * 3.8)
                arp_f = arp_seq[int(t * 4.0) % len(arp_seq)]
                arp = (0.6 * math.sin(2.0 * math.pi * arp_f * t) + 0.4 * math.sin(2.0 * math.pi * arp_f * 2.0 * t)) * math.exp(-(t * 4.0 % 1.0) * 7.5) * 0.12
                pad = 0.06 * math.sin(2.0 * math.pi * 110.0 * t) + 0.04 * math.sin(2.0 * math.pi * 164.81 * t)
                m_buf.append(int(max(-1.0, min(1.0, bass + arp + pad)) * 32767))
            self.music = self._make_sound(m_buf)
            self.music_channel = pygame.mixer.Channel(5)

            self.enabled = True
        except Exception:
            self.enabled = False

    def play_fire(self, weapon_id: str, volume: float = 0.75) -> None:
        if self.enabled and (snd := self.fire_sounds.get(weapon_id)) is not None:
            snd.set_volume(max(0.0, min(1.0, volume)))
            snd.play()

    def play_dry_fire(self) -> None:
        if self.enabled and self.dry_fire is not None:
            self.dry_fire.set_volume(0.75)
            self.dry_fire.play()

    def play_explosion(self, volume: float = 0.85) -> None:
        if self.enabled and self.explosion is not None:
            self.explosion.set_volume(max(0.0, min(1.0, volume)))
            self.explosion.play()

    def play_arty_incoming(self) -> None:
        if self.enabled and self.arty_incoming is not None:
            self.arty_incoming.set_volume(0.95)
            self.arty_incoming.play()

    def play_arty_impact(self) -> None:
        if self.enabled and self.arty_impact is not None:
            self.arty_impact.set_volume(1.0)
            self.arty_impact.play()

    def play_hurt(self) -> None:
        if self.enabled and self.hurt is not None:
            self.hurt.play()

    def play_armor_hit(self) -> None:
        if self.enabled and self.armor_hit is not None:
            self.armor_hit.play()

    def play_victory(self) -> None:
        if self.enabled and self.victory_snd is not None:
            self.victory_snd.set_volume(0.8)
            self.victory_snd.play()

    def update_buzz(self, drones: list, player_pos: pygame.Vector2, active_gameplay: bool, dt: float) -> None:
        if not self.enabled or self.buzz is None or self.buzz_channel is None:
            return
        if not active_gameplay or not drones:
            target_vol = 0.0
        else:
            min_dist = min(d.pos.distance_to(player_pos) for d in drones)
            proximity = max(0.0, min(1.0, 1.0 - min_dist / DRONE_BUZZ_MAX_DIST))
            dive_boost = 0.14 if any(getattr(d, "state", "") == "DIVE" and d.pos.distance_to(player_pos) < 420.0 for d in drones) else 0.0
            target_vol = min(0.75, (proximity ** 1.45) * 0.62 + dive_boost)

        smooth = 1.0 - math.exp(-10.0 * max(0.001, dt))
        self.current_buzz_vol += (target_vol - self.current_buzz_vol) * smooth
        if self.current_buzz_vol <= 0.015:
            self.buzz_channel.set_volume(0.0)
            return
        if not self.buzz_channel.get_busy():
            self.buzz_channel.play(self.buzz, loops=-1)
        self.buzz_channel.set_volume(self.current_buzz_vol)

    def update_music(self, active_gameplay: bool, intro: bool) -> None:
        if not self.enabled or self.music is None or self.music_channel is None:
            return
        if not self.music_channel.get_busy():
            self.music_channel.play(self.music, loops=-1)
        if active_gameplay:
            self.music_channel.set_volume(0.20)
        elif intro:
            self.music_channel.set_volume(0.13)
        else:
            self.music_channel.set_volume(0.05)


class ArtyStrike:
    def __init__(self, pos: pygame.Vector2, delay: float = ARTY_DELAY, radius: float = ARTY_RADIUS) -> None:
        self.pos = pygame.Vector2(pos)
        self.delay = delay
        self.total_delay = delay
        self.radius = radius

    def draw(self, screen: pygame.Surface, cam: pygame.Vector2) -> None:
        sp = world_to_screen(self.pos, cam)
        cx, cy = int(round(sp.x)), int(round(sp.y))
        r_px = max(12, int(round(self.radius * CAMERA_ZOOM)))
        prog = 1.0 - max(0.0, self.delay / max(0.01, self.total_delay))
        pygame.draw.circle(screen, (255, 70, 50), (cx, cy), r_px, 4)
        inner_r = max(4, int(round(r_px * prog)))
        pygame.draw.circle(screen, (255, 210, 80), (cx, cy), inner_r, 3)
        shell_y = cy - int(round((1.0 - prog) * 340 * CAMERA_ZOOM))
        pygame.draw.line(screen, (255, 190, 90), (cx, shell_y - 26), (cx, shell_y), 3)
        pygame.draw.circle(screen, OUTLINE, (cx, shell_y), 8)
        pygame.draw.circle(screen, (255, 90, 45), (cx, shell_y), 5)


class LootDrop:
    def __init__(self, pos: pygame.Vector2, kind: str, amount: int, ttl: float = LOOT_LIFETIME) -> None:
        self.pos = pygame.Vector2(pos)
        self.kind = kind
        self.amount = amount
        self.age = 0.0
        self.ttl = ttl

    def draw(self, screen: pygame.Surface, cam: pygame.Vector2, view_rect: pygame.Rect) -> None:
        if not view_rect.collidepoint(self.pos.x, self.pos.y):
            return
        if self.ttl <= 1.5 and int(self.ttl * 10) % 2 == 0:
            return
        sp = world_to_screen(self.pos, cam)
        cx, cy = int(round(sp.x)), int(round(sp.y))
        bob = int(round(math.sin(self.age * 5.0) * 3.0))
        if self.kind == "plate":
            rect = pygame.Rect(cx - 12, cy - 14 + bob, 24, 28)
            pygame.draw.rect(screen, OUTLINE, rect.inflate(4, 4), border_radius=5)
            pygame.draw.rect(screen, (176, 188, 204), rect, border_radius=4)
            pygame.draw.rect(screen, (224, 234, 244), rect.inflate(-8, -10), border_radius=2)
        elif self.kind == "medkit":
            rect = pygame.Rect(cx - 13, cy - 11 + bob, 26, 22)
            pygame.draw.rect(screen, OUTLINE, rect.inflate(4, 4), border_radius=5)
            pygame.draw.rect(screen, (240, 245, 250), rect, border_radius=4)
            pygame.draw.rect(screen, (220, 48, 48), (cx - 3, rect.top + 4, 6, rect.h - 8))
            pygame.draw.rect(screen, (220, 48, 48), (rect.left + 5, cy - 3 + bob, rect.w - 10, 6))
        else:
            rect = pygame.Rect(cx - 13, cy - 10 + bob, 26, 20)
            pygame.draw.rect(screen, OUTLINE, rect.inflate(4, 4), border_radius=4)
            pygame.draw.rect(screen, (92, 114, 72), rect, border_radius=3)
            pygame.draw.rect(screen, (230, 188, 72), (rect.left + 4, rect.top + 4, rect.w - 8, 5))


class RadioProp:
    def __init__(self) -> None:
        self.state = "HELD"
        self.pos = pygame.Vector2(0, 0)
        self.vel = pygame.Vector2(0, 0)
        self.angle = 0.0
        self.spin = 0.0

    def throw_from(self, origin: pygame.Vector2, direction: pygame.Vector2) -> None:
        d = safe_normalize(direction)
        self.state = "THROWN"
        self.pos = pygame.Vector2(origin) + d * 24.0
        self.vel = d * RADIO_THROW_SPEED
        self.angle = math.atan2(d.y, d.x)
        self.spin = random.choice((-14.0, 14.0))

    def reset_held(self) -> None:
        self.state = "HELD"
        self.vel.update(0, 0)
        self.spin = 0.0

    def draw(self, screen: pygame.Surface, cam: pygame.Vector2, view_rect: pygame.Rect) -> None:
        if self.state == "HELD" or not view_rect.collidepoint(self.pos.x, self.pos.y):
            return
        sp = world_to_screen(self.pos, cam)
        fwd = pygame.Vector2(math.cos(self.angle), math.sin(self.angle))
        right = pygame.Vector2(-fwd.y, fwd.x)
        pts = [
            (int(round(p.x)), int(round(p.y)))
            for p in (
                sp - fwd * 11 - right * 6,
                sp + fwd * 11 - right * 6,
                sp + fwd * 11 + right * 6,
                sp - fwd * 11 + right * 6,
            )
        ]
        pygame.draw.polygon(screen, OUTLINE, pts)
        pygame.draw.polygon(screen, (52, 62, 54), pts)
        ant = sp + fwd * 22 + right * 3
        pygame.draw.line(screen, OUTLINE, (int(round(sp.x)), int(round(sp.y))), (int(round(ant.x)), int(round(ant.y))), 3)
        pygame.draw.circle(screen, (80, 235, 130) if self.state == "THROWN" else (235, 190, 60), (int(round(sp.x)), int(round(sp.y))), 4)


class BloodPool:
    def __init__(self, pos: pygame.Vector2, radius: float, color: tuple[int, int, int]) -> None:
        self.pos = pygame.Vector2(pos)
        self.radius = radius
        self.color = color
        self.rx_scale = random.uniform(0.75, 1.35)
        self.ry_scale = random.uniform(0.70, 1.25)


class RoflPopup:
    def __init__(self, pos: pygame.Vector2, text: str, color: tuple[int, int, int]) -> None:
        self.pos = pygame.Vector2(pos)
        self.text = text
        self.color = color
        self.life = 1.05


class PerfMonitor:
    def __init__(self) -> None:
        self.frame_times_ms: list[float] = []
        self.max_frame_ms = 0.0
        self.opt_level = 0
        self.last_opt_reason = "FULL"
        self._bad = 0
        self._good = 0
        self.casings_cap = 24
        self.shrapnel_cap = MAX_SHRAPNEL

    def record_frame(self, dt_sec: float) -> None:
        ms = max(0.1, dt_sec * 1000.0)
        self.frame_times_ms.append(ms)
        if len(self.frame_times_ms) > 140:
            self.frame_times_ms.pop(0)
        if ms > self.max_frame_ms:
            self.max_frame_ms = ms
        if ms > LAG_THRESHOLD_MS:
            self._bad += 1
            self._good = 0
        else:
            self._good += 1
            self._bad = 0
        if self._bad >= 6 and self.opt_level < 3:
            self.opt_level += 1
            self._bad = 0
            self._apply()
        elif self._good >= 240 and self.opt_level > 0:
            self.opt_level -= 1
            self._good = 0
            self._apply()

    def _apply(self) -> None:
        presets = ((24, 64, "FULL"), (14, 44, "FX-LITE"), (8, 28, "NO-FX"), (0, 16, "TURBO"))
        self.casings_cap, self.shrapnel_cap, self.last_opt_reason = presets[self.opt_level]

    def force_step(self) -> None:
        self.opt_level = (self.opt_level + 1) % 4
        self._apply()

    @property
    def avg_ms(self) -> float:
        return sum(self.frame_times_ms) / len(self.frame_times_ms) if self.frame_times_ms else 16.7

    @property
    def fps_avg(self) -> float:
        return 1000.0 / max(0.1, self.avg_ms)

    @property
    def fps_1pct_low(self) -> float:
        if not self.frame_times_ms:
            return 60.0
        ordered = sorted(self.frame_times_ms, reverse=True)
        k = max(1, len(ordered) // 20)
        return 1000.0 / max(0.1, sum(ordered[:k]) / k)


class CoverBlock:
    def __init__(self, rect: pygame.Rect, kind: str, color: tuple, penetrable: bool = False) -> None:
        self.rect = pygame.Rect(rect)
        self.kind = kind
        self.color = color
        self.penetrable = penetrable
        self.wear = 0.0
        self.holes_local: list[tuple[int, int, int]] = []

    def punch_hole(self, world_pt: pygame.Vector2, damage: float = BULLET_WALL_DAMAGE) -> None:
        lx = max(2, min(max(2, self.rect.w - 2), int(world_pt.x - self.rect.left)))
        ly = max(2, min(max(2, self.rect.h - 2), int(world_pt.y - self.rect.top)))
        self.holes_local.append((lx, ly, random.randint(5, 8)))
        if len(self.holes_local) > 16:
            self.holes_local.pop(0)
        self.wear = min(1.0, self.wear + damage / 260.0)

    def has_hole_near(self, world_pt: pygame.Vector2, max_dist: float = 24.0) -> bool:
        lx, ly = world_pt.x - self.rect.left, world_pt.y - self.rect.top
        r2 = max_dist * max_dist
        for hx, hy, rad in self.holes_local:
            if (lx - hx) ** 2 + (ly - hy) ** 2 <= r2 + rad * rad:
                return True
        return False

    def draw(self, screen: pygame.Surface, cam: pygame.Vector2, view_rect: pygame.Rect) -> None:
        if not self.rect.colliderect(view_rect):
            return
        r = rect_to_screen(self.rect, cam)
        dark = 1.0 - 0.35 * self.wear
        col = (int(self.color[0] * dark), int(self.color[1] * dark), int(self.color[2] * dark))
        if self.kind != "wall":
            pygame.draw.rect(screen, (36, 40, 44), r.move(5, 6), border_radius=6)
        pygame.draw.rect(screen, OUTLINE, r, border_radius=4 if self.kind == "wall" else 5)
        pygame.draw.rect(screen, col, r.inflate(-4, -4), border_radius=3)


class BlastWave:
    def __init__(self, pos: pygame.Vector2, max_radius: float = DRONE_DETONATE_RADIUS) -> None:
        self.pos = pygame.Vector2(pos)
        self.radius = 16.0
        self.max_radius = max_radius
        self.life = 0.28
        self.max_life = 0.28


class Shrapnel:
    def __init__(self, pos: pygame.Vector2, vel: pygame.Vector2, bounces: int = SHRAPNEL_RICOCHETS, damage: float = SHRAPNEL_DAMAGE) -> None:
        self.pos = pygame.Vector2(pos)
        self.vel = pygame.Vector2(vel)
        self.life = 0.58
        self.bounces = bounces
        self.damage = damage


def resolve_circle_rect(pos: pygame.Vector2, radius: float, rect: pygame.Rect) -> bool:
    cx, cy = max(rect.left, min(pos.x, rect.right)), max(rect.top, min(pos.y, rect.bottom))
    dx, dy = pos.x - cx, pos.y - cy
    d2 = dx * dx + dy * dy
    if d2 < radius * radius:
        d = math.sqrt(d2) if d2 > 1e-5 else 1.0
        pos.x += (dx / d) * (radius - d)
        pos.y += (dy / d) * (radius - d)
        return True
    return False


class KamikazeDrone:
    def __init__(self, pos: pygame.Vector2, target_pos: pygame.Vector2, wave_num: int) -> None:
        self.pos = pygame.Vector2(pos)
        self.target = pygame.Vector2(target_pos)
        self.vel = pygame.Vector2(0, 0)
        self.angle = math.atan2(self.target.y - self.pos.y, self.target.x - self.pos.x)
        w_scale = max(0, wave_num - 1)
        self.hp = DRONE_HP + w_scale * 24.0
        self.max_hp = self.hp
        self.blast_damage = DRONE_BLAST_DAMAGE + w_scale * 12.0
        self.shrapnel_damage = SHRAPNEL_DAMAGE + w_scale * 6.0
        self.dive_trigger_dist = DRONE_DIVE_TRIGGER_DIST + min(140.0, w_scale * 16.0)
        self.lead_factor = min(0.75, 0.22 + w_scale * 0.06)
        self.rotor_phase = random.uniform(0.0, math.tau)
        self.age = 0.0
        self.orbit_dir = random.choice((-1.0, 1.0))
        self.orbit_radius = random.uniform(210.0, 340.0)
        self.orbit_timer = random.uniform(1.8, 3.4)
        self.feint_cd = random.uniform(1.6, 2.8)
        self.dive_cd = random.uniform(2.2, 3.8)
        self.dodge_cd = 0.0
        self.dodge_vec = pygame.Vector2(0, 0)
        self.state = "ENTRY"
        self.state_timer = 0.0
        self.dive_dir = pygame.Vector2(1.0, 0.0)
        self.dive_traveled = 0.0
        self.speed_mult = 1.0 + w_scale * DRONE_WAVE_SPEED_STEP
        self.stuck_anchor = pygame.Vector2(pos)
        self.stuck_timer = 0.0

    def _arena_bounds(self) -> pygame.Rect:
        margin = WALL_THICKNESS + 24
        return pygame.Rect(margin, margin, WORLD_W - margin * 2, WORLD_H - margin * 2)

    def _inner_covers(self, covers: list[CoverBlock]) -> list[CoverBlock]:
        return covers[4:] if len(covers) > 4 else covers

    def _hits_inner_cover(self, pt: pygame.Vector2, covers: list[CoverBlock], radius: float = 14.0) -> bool:
        for cov in self._inner_covers(covers):
            cx = max(cov.rect.left, min(pt.x, cov.rect.right))
            cy = max(cov.rect.top, min(pt.y, cov.rect.bottom))
            if (pt.x - cx) ** 2 + (pt.y - cy) ** 2 <= radius * radius:
                return True
        return False

    def _resolve_covers(self, covers: list[CoverBlock], radius: float = 17.0) -> bool:
        hit_any = False
        for cov in self._inner_covers(covers):
            if resolve_circle_rect(self.pos, radius, cov.rect):
                hit_any = True
        return hit_any

    def notice_bullet(self, seg_a: pygame.Vector2, seg_b: pygame.Vector2, bullet_vel: pygame.Vector2, covers: list[CoverBlock] | None = None) -> None:
        if self.dodge_cd > 0.0 or self.state in ("DIVE", "ENTRY"):
            return
        if point_segment_dist_sq(self.pos, seg_a, seg_b) <= DRONE_DODGE_RADIUS * DRONE_DODGE_RADIUS:
            b_dir = safe_normalize(bullet_vel)
            perp_l = pygame.Vector2(-b_dir.y, b_dir.x)
            perp_r = pygame.Vector2(b_dir.y, -b_dir.x)
            to_drone = self.pos - seg_a
            side = perp_l if to_drone.dot(perp_l) >= to_drone.dot(perp_r) else perp_r
            if covers is not None and self._hits_inner_cover(self.pos + side * 46.0, covers, radius=18.0):
                side = -side
            self.dodge_vec = side * 1.85 + b_dir * 0.35
            self.dodge_cd = DRONE_DODGE_COOLDOWN
            if self.state == "FEINT":
                self.state = "ORBIT"
                self.orbit_dir *= -1.0

    def update(
        self,
        dt: float,
        player_pos: pygame.Vector2,
        player_vel: pygame.Vector2,
        covers: list[CoverBlock],
        peers: list["KamikazeDrone"],
        popups_cb,
    ) -> bool:
        self.age += dt
        self.rotor_phase += dt * 52.0
        self.dodge_cd = max(0.0, self.dodge_cd - dt)
        self.feint_cd = max(0.0, self.feint_cd - dt)
        self.dive_cd = max(0.0, self.dive_cd - dt)
        self.dodge_vec *= max(0.0, 1.0 - 7.5 * dt)

        bounds = self._arena_bounds()
        inside_arena = bounds.collidepoint(self.pos.x, self.pos.y)

        if inside_arena:
            self.stuck_timer += dt
            if self.stuck_timer >= 0.65:
                if self.pos.distance_to(self.stuck_anchor) < 32.0:
                    to_player = safe_normalize(player_pos - self.pos)
                    self.state = "ORBIT"
                    self.orbit_dir *= -1.0
                    self.vel = (to_player * 0.7 + pygame.Vector2(-to_player.y, to_player.x) * self.orbit_dir * 0.7) * (DRONE_CRUISE_SPEED * self.speed_mult)
                    self.pos += self.vel * 0.08
                    self._resolve_covers(covers, radius=16.0)
                self.stuck_anchor = pygame.Vector2(self.pos)
                self.stuck_timer = 0.0
        else:
            self.stuck_anchor = pygame.Vector2(self.pos)
            self.stuck_timer = 0.0

        if self.state == "ENTRY" or not inside_arena:
            entry_target = pygame.Vector2(
                max(bounds.left + 80, min(bounds.right - 80, player_pos.x)),
                max(bounds.top + 80, min(bounds.bottom - 80, player_pos.y)),
            )
            dir_in = safe_normalize(entry_target - self.pos)
            self.vel = dir_in * (DRONE_CRUISE_SPEED * 1.15 * self.speed_mult)
            self.pos += self.vel * dt
            self._resolve_covers(covers, radius=15.0)
            self.angle = math.atan2(self.vel.y, self.vel.x)
            if bounds.collidepoint(self.pos.x, self.pos.y):
                self.state = "ORBIT"
            return self.pos.distance_to(player_pos) <= 42.0

        if self.state == "DIVE":
            step = self.dive_dir * (DRONE_DIVE_SPEED * self.speed_mult) * dt
            self.pos += step
            self.dive_traveled += step.length()
            self.vel = self.dive_dir * (DRONE_DIVE_SPEED * self.speed_mult)
            self.angle = math.atan2(self.dive_dir.y, self.dive_dir.x)
            if self._resolve_covers(covers, radius=16.0) or not bounds.collidepoint(self.pos.x, self.pos.y):
                return True
            return self.pos.distance_to(player_pos) <= 44.0 or self.dive_traveled >= DRONE_DIVE_MAX_DIST

        if self.state == "FEINT":
            self.state_timer -= dt
            step = self.dive_dir * (DRONE_DIVE_SPEED * 0.86 * self.speed_mult) * dt
            self.pos += step
            self.dive_traveled += step.length()
            self.vel = self.dive_dir * (DRONE_DIVE_SPEED * 0.86 * self.speed_mult)
            self.angle = math.atan2(self.dive_dir.y, self.dive_dir.x)
            hit_cov = self._resolve_covers(covers, radius=16.0)
            if self.state_timer <= 0.0 or hit_cov or not bounds.collidepoint(self.pos.x, self.pos.y):
                self.pos.x = max(bounds.left, min(bounds.right, self.pos.x))
                self.pos.y = max(bounds.top, min(bounds.bottom, self.pos.y))
                perp = pygame.Vector2(-self.dive_dir.y, self.dive_dir.x) * self.orbit_dir
                self.vel = (perp * 0.9 - self.dive_dir * 0.45) * (DRONE_CRUISE_SPEED * self.speed_mult)
                self.state = "ORBIT"
                self.orbit_timer = 1.4
                self.dive_cd = 2.0
            return False

        dist_p = player_pos.distance_to(self.pos)
        predicted = player_pos + player_vel * (min(0.48, dist_p / max(1.0, DRONE_DIVE_SPEED)) * self.lead_factor)

        if dist_p <= self.dive_trigger_dist * 1.25 and self.dive_cd <= 0.0 and self.dodge_cd <= 0.0:
            if self.feint_cd <= 0.0 and random.random() < 0.62:
                self.state = "FEINT"
                self.state_timer = 0.34
                self.dive_traveled = 0.0
                off = pygame.Vector2(-(predicted.y - self.pos.y), predicted.x - self.pos.x) * (self.orbit_dir * 0.28)
                self.dive_dir = safe_normalize((predicted + off) - self.pos, self.vel)
                self.feint_cd = random.uniform(2.6, 4.4)
                popups_cb(self.pos + pygame.Vector2(0, -26), "ЛОЖНЫЙ!", (255, 200, 90))
                return False
            if dist_p <= self.dive_trigger_dist:
                self.state = "DIVE"
                self.dive_dir = safe_normalize(predicted - self.pos, self.vel)
                self.dive_traveled = 0.0
                self.dive_cd = 3.2
                return False

        self.orbit_timer -= dt
        if self.orbit_timer <= 0.0:
            self.orbit_dir *= -1.0
            self.orbit_radius = random.uniform(195.0, 355.0)
            self.orbit_timer = random.uniform(1.6, 3.2)

        to_player = player_pos - self.pos
        radial = safe_normalize(to_player)
        tangent = pygame.Vector2(-radial.y, radial.x) * self.orbit_dir
        radial_err = (dist_p - self.orbit_radius) / 140.0
        radial_pull = radial * max(-0.85, min(1.15, radial_err))

        sep = pygame.Vector2(0, 0)
        for other in peers:
            if other is self:
                continue
            diff = self.pos - other.pos
            d2 = diff.length_squared()
            if 1.0 < d2 < 120.0 * 120.0:
                d = math.sqrt(d2)
                sep += (diff / d) * ((120.0 - d) / 120.0) * 1.4

        weave = tangent * (1.15 + 0.35 * math.sin(self.age * 4.8))
        desired_vel = safe_normalize(weave + radial_pull + sep + self.dodge_vec) * (
            (DRONE_ORBIT_SPEED if self.state == "ORBIT" else DRONE_CRUISE_SPEED) * self.speed_mult
        )
        self.vel += (desired_vel - self.vel) * (1.0 - math.exp(-11.0 * dt))
        self.pos += self.vel * dt
        if self._resolve_covers(covers, radius=17.0):
            self.vel *= 0.65
            if random.random() < 0.12:
                self.orbit_dir *= -1.0
        self.pos.x = max(bounds.left, min(bounds.right, self.pos.x))
        self.pos.y = max(bounds.top, min(bounds.bottom, self.pos.y))
        self.angle = math.atan2(self.vel.y, self.vel.x)
        return self.pos.distance_to(player_pos) <= 42.0

    def draw(self, screen: pygame.Surface, cam: pygame.Vector2) -> None:
        sp = world_to_screen(self.pos, cam)
        cx, cy = int(round(sp.x)), int(round(sp.y))
        r_arm = max(10, int(round(18 * CAMERA_ZOOM)))
        fwd = pygame.Vector2(math.cos(self.angle), math.sin(self.angle))
        right = pygame.Vector2(-fwd.y, fwd.x)
        for sx, sy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
            tip = sp + right * (sx * r_arm * 0.7) + fwd * (sy * r_arm * 0.7)
            tx, ty = int(round(tip.x)), int(round(tip.y))
            pygame.draw.line(screen, OUTLINE, (cx, cy), (tx, ty), 5)
            pygame.draw.line(screen, (68, 76, 88), (cx, cy), (tx, ty), 3)
            blade_r = max(4, int(round((7 + 2 * math.sin(self.rotor_phase + sx + sy)) * CAMERA_ZOOM)))
            pygame.draw.circle(screen, (220, 232, 244), (tx, ty), blade_r, 2)
        body_r = max(6, int(round(9 * CAMERA_ZOOM)))
        pygame.draw.circle(screen, OUTLINE, (cx, cy), body_r + 2)
        body_col = (255, 50, 25) if self.state == "DIVE" else ((255, 195, 45) if self.state == "FEINT" else (218, 54, 54))
        pygame.draw.circle(screen, body_col, (cx, cy), body_r)
        nose = sp + fwd * (body_r + 4)
        pygame.draw.circle(screen, (255, 225, 70), (int(round(nose.x)), int(round(nose.y))), max(3, int(round(4 * CAMERA_ZOOM))))


def segment_rect_hit(a: pygame.Vector2, b: pygame.Vector2, rect: pygame.Rect) -> tuple[bool, pygame.Vector2, pygame.Vector2]:
    seg_rect = pygame.Rect(min(a.x, b.x) - 2, min(a.y, b.y) - 2, abs(b.x - a.x) + 4, abs(b.y - a.y) + 4)
    if not rect.colliderect(seg_rect):
        return False, b, pygame.Vector2(0, -1)
    clipped = rect.clipline(a.x, a.y, b.x, b.y)
    if not clipped:
        return False, b, pygame.Vector2(0, -1)
    hx, hy = clipped[0]
    hit = pygame.Vector2(hx, hy)
    dl, dr, dt, db = abs(hx - rect.left), abs(rect.right - hx), abs(hy - rect.top), abs(rect.bottom - hy)
    m = min(dl, dr, dt, db)
    n = (
        pygame.Vector2(-1, 0)
        if m == dl
        else (pygame.Vector2(1, 0) if m == dr else (pygame.Vector2(0, -1) if m == dt else pygame.Vector2(0, 1)))
    )
    return True, hit, n


def is_hugging_wall(pos: pygame.Vector2, body_radius: float, covers: list[CoverBlock]) -> bool:
    margin = body_radius + WALL_HUG_DIST
    if (
        pos.x <= WALL_THICKNESS + margin
        or pos.x >= WORLD_W - WALL_THICKNESS - margin
        or pos.y <= WALL_THICKNESS + margin
        or pos.y >= WORLD_H - WALL_THICKNESS - margin
    ):
        return True
    for cov in covers[4:]:
        cx = max(cov.rect.left, min(pos.x, cov.rect.right))
        cy = max(cov.rect.top, min(pos.y, cov.rect.bottom))
        if (pos.x - cx) ** 2 + (pos.y - cy) ** 2 <= margin * margin:
            return True
    return False


def draw_weapon_topdown(surf: pygame.Surface, gx: float, gy: float, weapon_id: str, reload_phase: int, muzzle_timer: float) -> None:
    gun_dark, gun_metal, gun_hi = (26, 29, 36), (82, 92, 108), (160, 174, 194)
    wood_mid, wood_hi = (128, 70, 38), (176, 112, 64)
    x, y = gx, gy + (3.2 if reload_phase > 0 else 0.0)
    if weapon_id == "pistol":
        pygame.draw.rect(surf, OUTLINE, (int(x + 2), int(y), 14, 5))
        pygame.draw.rect(surf, gun_metal, (int(x + 3), int(y + 1), 12, 3))
        if muzzle_timer > 0 and reload_phase == 0:
            pygame.draw.rect(surf, (255, 205, 70), (int(x + 17), int(y), 5, 4))
    elif weapon_id == "mg":
        pygame.draw.rect(surf, OUTLINE, (int(x - 12), int(y - 2), 14, 8))
        pygame.draw.rect(surf, gun_dark, (int(x - 11), int(y - 1), 12, 6))
        pygame.draw.rect(surf, OUTLINE, (int(x + 2), int(y - 2), 34, 7))
        pygame.draw.rect(surf, gun_metal, (int(x + 3), int(y - 1), 32, 5))
        pygame.draw.circle(surf, (108, 122, 92), (int(x + 12), int(y + 6)), 5)
        if muzzle_timer > 0 and reload_phase == 0:
            pygame.draw.rect(surf, (255, 195, 50), (int(x + 37), int(y - 2), 9, 7))
    elif weapon_id == "shotgun":
        pygame.draw.rect(surf, OUTLINE, (int(x - 10), int(y), 10, 4))
        pygame.draw.rect(surf, wood_mid, (int(x - 9), int(y + 1), 8, 2))
        pygame.draw.rect(surf, OUTLINE, (int(x), int(y - 1), 24, 5))
        pygame.draw.rect(surf, gun_hi, (int(x + 1), int(y), 22, 3))
        pygame.draw.rect(surf, wood_hi, (int(x + 12), int(y + 2), 9, 3))
        if muzzle_timer > 0 and reload_phase == 0:
            pygame.draw.rect(surf, (255, 190, 50), (int(x + 25), int(y - 2), 8, 6))
    else:
        pygame.draw.rect(surf, OUTLINE, (int(x - 10), int(y), 10, 4))
        pygame.draw.rect(surf, gun_dark, (int(x - 9), int(y + 1), 8, 2))
        pygame.draw.rect(surf, OUTLINE, (int(x), int(y - 1), 14, 6))
        pygame.draw.rect(surf, gun_metal, (int(x + 1), int(y), 12, 4))
        pygame.draw.rect(surf, OUTLINE, (int(x + 14), int(y - 1), 9, 4))
        pygame.draw.rect(surf, wood_mid, (int(x + 15), int(y), 7, 2))
        pygame.draw.rect(surf, gun_hi, (int(x + 23), int(y + 1), 13, 2))
        if muzzle_timer > 0 and reload_phase == 0:
            pygame.draw.rect(surf, (255, 195, 50), (int(x + 37), int(y), 6, 4))


def draw_weapon_icon(screen: pygame.Surface, rect: pygame.Rect, weapon_id: str) -> None:
    cx, iy = rect.centerx, rect.top + 28
    if weapon_id == "rifle":
        pygame.draw.rect(screen, (128, 70, 38), (cx - 42, iy + 2, 16, 8), border_radius=2)
        pygame.draw.rect(screen, (82, 92, 108), (cx - 26, iy, 30, 10), border_radius=2)
        pygame.draw.rect(screen, (176, 112, 64), (cx - 12, iy + 8, 12, 11), border_radius=2)
        pygame.draw.rect(screen, (160, 174, 194), (cx + 4, iy + 2, 34, 5))
    elif weapon_id == "shotgun":
        pygame.draw.rect(screen, (128, 70, 38), (cx - 44, iy + 2, 22, 9), border_radius=2)
        pygame.draw.rect(screen, (160, 174, 194), (cx - 22, iy, 54, 8), border_radius=2)
        pygame.draw.rect(screen, (176, 112, 64), (cx - 4, iy + 7, 28, 7), border_radius=2)
    elif weapon_id == "mg":
        pygame.draw.rect(screen, (68, 76, 88), (cx - 42, iy - 1, 22, 14), border_radius=2)
        pygame.draw.rect(screen, (140, 152, 168), (cx - 20, iy + 2, 62, 8), border_radius=2)
        pygame.draw.rect(screen, (106, 124, 86), (cx - 10, iy + 11, 18, 11), border_radius=2)
    else:
        pygame.draw.rect(screen, (82, 92, 108), (cx - 18, iy, 36, 9), border_radius=2)
        pygame.draw.rect(screen, (46, 52, 62), (cx - 14, iy + 8, 11, 14), border_radius=2)


def render_soldier_phase(weapon_id: str, reload_phase: int, armor_charges: int) -> pygame.Surface:
    surf = pygame.Surface((SPRITE_RES, SPRITE_RES), pygame.SRCALPHA)
    camo_base, camo_hi = (72, 88, 66), (116, 134, 104)
    pack_mid = (84, 98, 72)
    if armor_charges > 0:
        plate_dark, plate_mid, plate_hi = (98, 106, 118), (156, 166, 178), (208, 216, 226)
    else:
        plate_dark, plate_mid, plate_hi = (32, 37, 46), (58, 66, 80), (98, 110, 128)
    pygame.draw.ellipse(surf, OUTLINE, (14, 22, 16, 20))
    pygame.draw.ellipse(surf, pack_mid, (16, 24, 12, 16))
    pygame.draw.circle(surf, OUTLINE, (29, 32), 11)
    pygame.draw.circle(surf, plate_mid, (29, 32), 9)
    pygame.draw.circle(surf, plate_hi, (30, 32), 6)
    gx, gy = 26.0, 33.5
    draw_weapon_topdown(surf, gx, gy, weapon_id, reload_phase, 0.0)
    pygame.draw.circle(surf, OUTLINE, (int(gx + 16), int(gy - 1)), 4)
    pygame.draw.circle(surf, (72, 80, 92), (int(gx + 16), int(gy - 1)), 2)
    pygame.draw.circle(surf, OUTLINE, (31, 30), 8)
    pygame.draw.circle(surf, camo_base, (31, 30), 6)
    pygame.draw.circle(surf, camo_hi, (32, 30), 4)
    pygame.draw.rect(surf, (36, 194, 246), (37, 28, 3, 5))
    pygame.draw.rect(surf, plate_dark, (28, 22, 6, 3))
    pygame.draw.rect(surf, plate_dark, (28, 37, 6, 3))
    return surf


def build_soldier_cache() -> dict[tuple[str, int], list[list[pygame.Surface]]]:
    scale_f = SPRITE_SCALE * CAMERA_ZOOM
    cache: dict[tuple[str, int], list[list[pygame.Surface]]] = {}
    for w_id in WEAPON_ORDER:
        for has_armor in (0, 1):
            phases = []
            for phase in (0, 1, 2):
                base = render_soldier_phase(w_id, phase, has_armor)
                angles = []
                for i in range(36):
                    rot = pygame.transform.rotate(base, -i * 10.0)
                    angles.append(
                        pygame.transform.scale(
                            rot,
                            (max(1, int(round(rot.get_width() * scale_f))), max(1, int(round(rot.get_height() * scale_f)))),
                        )
                    )
                phases.append(angles)
            cache[(w_id, has_armor)] = phases
    return cache


def draw_russian_flag(surf: pygame.Surface, pole_x: int, pole_y: int) -> None:
    pygame.draw.line(surf, OUTLINE, (pole_x, pole_y - 126), (pole_x, pole_y + 10), 10)
    pygame.draw.line(surf, (132, 92, 54), (pole_x, pole_y - 124), (pole_x, pole_y + 8), 6)
    pygame.draw.circle(surf, (226, 188, 72), (pole_x, pole_y - 128), 8)
    fw, fh = 126, 72
    fx, fy = pole_x + 3, pole_y - 120
    stripe_h = fh // 3
    pygame.draw.rect(surf, OUTLINE, (fx - 2, fy - 2, fw + 4, fh + 4), border_radius=3)
    pygame.draw.rect(surf, (245, 247, 250), (fx, fy, fw, stripe_h))
    pygame.draw.rect(surf, (24, 68, 172), (fx, fy + stripe_h, fw, stripe_h))
    pygame.draw.rect(surf, (214, 42, 42), (fx, fy + stripe_h * 2, fw, fh - stripe_h * 2))


def generate_procedural_map(map_id: str, seed: int) -> tuple[pygame.Surface, list[CoverBlock]]:
    meta = MAP_META[map_id]
    rng = random.Random(seed)
    surf = pygame.Surface((WORLD_W, WORLD_H))
    surf.fill(meta["bg"])
    yard = pygame.Rect(110, 140, WORLD_W - 220, WORLD_H - 250)

    if map_id == "yard":
        pygame.draw.rect(surf, (86, 90, 94), yard, border_radius=26)
        pygame.draw.rect(surf, (132, 136, 138), (yard.left, rng.randint(yard.top + 360, yard.bottom - 360) - 42, yard.w, 84))
    elif map_id == "desert":
        pygame.draw.rect(surf, (212, 184, 132), yard, border_radius=26)
        for _ in range(7):
            pygame.draw.ellipse(surf, (186, 152, 98), (rng.randint(yard.left + 80, yard.right - 460), rng.randint(yard.top + 80, yard.bottom - 260), rng.randint(360, 560), rng.randint(180, 290)))
    elif map_id == "forest":
        pygame.draw.rect(surf, (56, 94, 62), yard, border_radius=26)
        pygame.draw.rect(surf, (94, 78, 56), (yard.left, rng.randint(yard.top + 340, yard.bottom - 340) - 34, yard.w, 68))
    elif map_id == "winter":
        pygame.draw.rect(surf, (226, 236, 246), yard, border_radius=26)
        for _ in range(9):
            pygame.draw.ellipse(surf, (194, 210, 226), (rng.randint(yard.left + 80, yard.right - 460), rng.randint(yard.top + 80, yard.bottom - 260), rng.randint(340, 540), rng.randint(160, 260)))
    elif map_id == "bridge":
        pygame.draw.rect(surf, (52, 78, 102), yard, border_radius=26)
        pygame.draw.rect(surf, (108, 114, 122), (240, 180, WORLD_W - 480, WORLD_H - 360), border_radius=12)
    else:
        pygame.draw.rect(surf, (82, 86, 94), yard, border_radius=26)
        pygame.draw.rect(surf, (112, 118, 126), (rng.randint(yard.left + 460, yard.right - 460) - 60, yard.top, 120, yard.h))

    for _ in range(600):
        v = rng.randint(-16, 16)
        base = meta["bg"]
        col = (max(0, min(255, base[0] + v)), max(0, min(255, base[1] + v)), max(0, min(255, base[2] + v)))
        pygame.draw.circle(surf, col, (rng.randint(yard.left + 8, yard.right - 8), rng.randint(yard.top + 8, yard.bottom - 8)), 2)

    pygame.draw.rect(surf, OUTLINE, yard, width=4, border_radius=26)
    sb_x, sb_y = WORLD_W // 2 - 170, WORLD_H // 2 + 220
    pygame.draw.rect(surf, OUTLINE, (sb_x - 4, sb_y - 4, 348, 218), border_radius=10)
    pygame.draw.rect(surf, (206, 188, 142), (sb_x + 12, sb_y + 12, 316, 186), border_radius=5)
    draw_russian_flag(surf, sb_x + 95, sb_y + 130)

    wall_col = meta["wall"]
    covers: list[CoverBlock] = [
        CoverBlock(pygame.Rect(0, 0, WORLD_W, WALL_THICKNESS), "wall", wall_col, False),
        CoverBlock(pygame.Rect(0, WORLD_H - WALL_THICKNESS, WORLD_W, WALL_THICKNESS), "wall", wall_col, False),
        CoverBlock(pygame.Rect(0, 0, WALL_THICKNESS, WORLD_H), "wall", wall_col, False),
        CoverBlock(pygame.Rect(WORLD_W - WALL_THICKNESS, 0, WALL_THICKNESS, WORLD_H), "wall", wall_col, False),
    ]
    spawn_safe = pygame.Rect(int(WORLD_W * 0.5 - 240), int(WORLD_H * 0.65 - 220), 480, 440)
    strongpoint_safe = pygame.Rect(sb_x - 60, sb_y - 60, 468, 338)

    for _ in range(48):
        if len(covers) - 4 >= 16:
            break
        kind = rng.choice(("wall", "crate", "garage"))
        w_r = rng.randint(240, 380) if kind != "crate" else 96
        h_r = 42 if kind == "wall" else (96 if kind == "crate" else 150)
        rect = pygame.Rect(
            rng.randint(WALL_THICKNESS + 90, WORLD_W - WALL_THICKNESS - 90 - w_r),
            rng.randint(WALL_THICKNESS + 90, WORLD_H - WALL_THICKNESS - 90 - h_r),
            w_r,
            h_r,
        )
        if rect.colliderect(spawn_safe) or rect.colliderect(strongpoint_safe):
            continue
        if any(rect.inflate(56, 56).colliderect(c.rect) for c in covers[4:]):
            continue
        col = (134, 92, 54) if kind == "crate" else wall_col
        covers.append(CoverBlock(rect, kind, col, kind == "crate"))

    return surf, covers


class Stick:
    def __init__(self, floating: bool = False, bounds: pygame.Rect | None = None) -> None:
        self.center = pygame.Vector2(0, 0)
        self.offset = pygame.Vector2(0, 0)
        self.radius = 84.0
        self.active_id = None
        self.floating = floating
        self.bounds = bounds.copy() if bounds is not None else None

    @property
    def knob(self) -> pygame.Vector2:
        return self.center + self.offset * self.radius

    def set_geometry(self, center: pygame.Vector2, radius: float, bounds: pygame.Rect | None = None) -> None:
        self.center = pygame.Vector2(center)
        self.radius = max(1.0, radius)
        if bounds is not None:
            self.bounds = bounds.copy()

    def press(self, pt: pygame.Vector2, pid) -> bool:
        if self.floating and self.bounds is not None:
            if not self.bounds.collidepoint(pt.x, pt.y):
                return False
            self.center = pygame.Vector2(pt)
            self.offset.update(0, 0)
            self.active_id = pid
            return True
        if pt.distance_to(self.center) <= self.radius * 1.45:
            self.active_id = pid
            return self.move(pt, pid)
        return False

    def move(self, pt: pygame.Vector2, pid) -> bool:
        if self.active_id != pid:
            return False
        delta = pt - self.center
        if delta.length() > self.radius:
            delta.scale_to_length(self.radius)
        self.offset = delta / self.radius
        return True

    def release(self, pid=None) -> bool:
        if pid is not None and self.active_id != pid:
            return False
        self.active_id = None
        self.offset.update(0, 0)
        return True

    def vector(self) -> pygame.Vector2:
        return pygame.Vector2(self.offset) if (self.active_id is not None and self.offset.length() > 0.14) else pygame.Vector2(0, 0)


def build_layout(w: int, h: int):
    hud_h = max(76, int(h * 0.075))
    panel_h = max(240, min(340, int(h * 0.25)))
    if hud_h + panel_h > h - 140:
        panel_h = max(140, h - hud_h - 140)
    arena_bottom = h - panel_h
    joy_r = max(54, min(94, int(w * 0.125), int(panel_h * 0.34)))
    stick_y = arena_bottom + int(panel_h * 0.62)
    move_center = pygame.Vector2(joy_r + 28, stick_y)
    aim_center = pygame.Vector2(w - joy_r - 28, stick_y)
    gap = 12
    btn_h = max(46, min(64, int(panel_h * 0.22)))
    btn_y = arena_bottom + 12
    btn_w = max(110, (w - 56 - gap) // 2)
    stick_top = btn_y + btn_h + 8
    stick_h = max(60, h - stick_top - 8)
    mid_x = w // 2
    move_bounds = pygame.Rect(0, stick_top, mid_x, stick_h)
    aim_bounds = pygame.Rect(mid_x, stick_top, w - mid_x, stick_h)
    return (
        hud_h,
        arena_bottom,
        panel_h,
        joy_r,
        move_center,
        aim_center,
        pygame.Rect(28, btn_y, btn_w, btn_h),
        pygame.Rect(28 + (btn_w + gap), btn_y, btn_w, btn_h),
        move_bounds,
        aim_bounds,
        btn_h,
    )


def draw_intro_screen(
    screen: pygame.Surface,
    w: int,
    h: int,
    selected_weapon: str,
    map_name: str,
    anim_time: float,
    title_font: pygame.font.Font,
    sub_font: pygame.font.Font,
    btn_font: pygame.font.Font,
    stat_font: pygame.font.Font,
) -> tuple[pygame.Rect, dict[str, pygame.Rect]]:
    screen.fill((15, 21, 28))
    grid_step = 48
    offset = int((anim_time * 18) % grid_step)
    for x in range(-grid_step + offset, w + grid_step, grid_step):
        pygame.draw.line(screen, (24, 34, 46), (x, 0), (x, h), 1)
    for y in range(-grid_step + offset, h + grid_step, grid_step):
        pygame.draw.line(screen, (24, 34, 46), (0, y), (w, y), 1)
    pygame.draw.rect(screen, (194, 162, 74), (16, 16, w - 32, h - 32), width=2, border_radius=18)

    card_w = min(760, w - 28)
    card_h = min(520, h - 44)
    card = pygame.Rect(w // 2 - card_w // 2, h // 2 - card_h // 2, card_w, card_h)
    pygame.draw.rect(screen, (28, 35, 45), card, border_radius=18)
    pygame.draw.rect(screen, (218, 188, 96), card, width=3, border_radius=18)

    line1 = title_font.render("БОЕЦ, ЗАЩИТИ ОПОРНИК!", True, (248, 250, 252))
    screen.blit(line1, line1.get_rect(center=(w // 2, card.top + 44)))
    line2 = sub_font.render(f"Карта: {map_name}  •  10 волн (1→2→{MAX_ACTIVE_DRONES} дрона)", True, (226, 200, 118))
    screen.blit(line2, line2.get_rect(center=(w // 2, card.top + 80)))

    gap = 10
    bw = (card_w - 48 - gap * (len(WEAPON_ORDER) - 1)) // len(WEAPON_ORDER)
    bh = 160
    by = card.top + 114
    weapon_rects: dict[str, pygame.Rect] = {}
    for idx, w_id in enumerate(WEAPON_ORDER):
        rect = pygame.Rect(card.left + 24 + idx * (bw + gap), by, bw, bh)
        weapon_rects[w_id] = rect
        active = w_id == selected_weapon
        pygame.draw.rect(screen, (48, 96, 146) if active else (38, 46, 58), rect, border_radius=12)
        pygame.draw.rect(screen, (255, 224, 110) if active else (106, 118, 134), rect, width=3 if active else 2, border_radius=12)
        draw_weapon_icon(screen, rect, w_id)
        cfg = WEAPONS[w_id]
        name_lbl = btn_font.render(cfg["name"], True, (255, 255, 255))
        screen.blit(name_lbl, name_lbl.get_rect(center=(rect.centerx, rect.top + 80)))
        dmg_total = int(cfg["damage"] * cfg["pellets"])
        st1 = stat_font.render(f"УР:{dmg_total} МП:{cfg['mag_size']}", True, (226, 236, 246))
        st2 = stat_font.render(f"КД:{cfg['fire_interval']:.3f}с РЛ:{cfg['reload_time']:.1f}с", True, (186, 204, 224))
        screen.blit(st1, st1.get_rect(center=(rect.centerx, rect.top + 110)))
        screen.blit(st2, st2.get_rect(center=(rect.centerx, rect.top + 134)))

    start_w = min(340, card_w - 64)
    start_h = 74
    start_rect = pygame.Rect(w // 2 - start_w // 2, card.bottom - start_h - 26, start_w, start_h)
    pygame.draw.rect(screen, (46, 144, 82), start_rect, border_radius=16)
    pygame.draw.rect(screen, (248, 252, 250), start_rect, width=3, border_radius=16)
    lbl = sub_font.render("В БОЙ", True, (255, 255, 255))
    screen.blit(lbl, lbl.get_rect(center=start_rect.center))
    return start_rect, weapon_rects


def draw_end_screen(
    screen: pygame.Surface,
    w: int,
    h: int,
    title_text: str,
    stats_text: str,
    overlay_col: tuple[int, int, int, int],
    title_font: pygame.font.Font,
    sub_font: pygame.font.Font,
    btn_font: pygame.font.Font,
) -> pygame.Rect:
    overlay = pygame.Surface((w, h), pygame.SRCALPHA)
    overlay.fill(overlay_col)
    screen.blit(overlay, (0, 0))
    title = title_font.render(title_text, True, (245, 250, 248))
    screen.blit(title, title.get_rect(center=(w // 2, h // 2 - 64)))
    stats = sub_font.render(stats_text, True, (255, 220, 175))
    screen.blit(stats, stats.get_rect(center=(w // 2, h // 2 - 20)))
    menu_rect = pygame.Rect(w // 2 - 140, h // 2 + 28, 280, 68)
    pygame.draw.rect(screen, (38, 42, 48), menu_rect, border_radius=14)
    pygame.draw.rect(screen, (245, 248, 250), menu_rect, width=2, border_radius=14)
    lbl = btn_font.render("В МЕНЮ", True, (255, 255, 255))
    screen.blit(lbl, lbl.get_rect(center=menu_rect.center))
    return menu_rect


def main() -> None:
    pygame.init()
    screen = pygame.display.set_mode((720, 1280), pygame.RESIZABLE)
    pygame.display.set_caption("Советский двор — Зима и рой")
    clock = pygame.time.Clock()

    hud_font = safe_font(18, bold=True)
    sub_font = safe_font(13)
    stat_font = safe_font(11, bold=True)
    intro_sub_font = safe_font(24, bold=True)
    btn_font = safe_font(13, bold=True)
    joy_font = safe_font(14, bold=True)
    dead_font = safe_font(30, bold=True)
    hp_center_font = safe_font(20, bold=True)
    popup_font = safe_font(16, bold=True)

    sounds = SoundBank()
    perf = PerfMonitor()
    soldier_cache = build_soldier_cache()

    move_stick, aim_stick = Stick(floating=True), Stick(floating=True)
    w, h = screen.get_size()
    hud_h, arena_bottom, panel_h, joy_r, move_center, aim_center, aim_btn, reload_btn, move_bounds, aim_bounds, btn_h = build_layout(w, h)
    move_stick.set_geometry(move_center, joy_r, move_bounds)
    aim_stick.set_geometry(aim_center, joy_r, aim_bounds)
    arena_h = max(120, arena_bottom - hud_h)

    map_idx = random.randrange(len(MAP_ORDER))
    proc_seed = random.randint(1000, 999999)
    cur_bg, covers = generate_procedural_map(MAP_ORDER[map_idx], proc_seed)
    bg_scaled_cache: pygame.Surface | None = None
    bg_cache_key: tuple[int, int] | None = None

    def get_bg_scaled() -> pygame.Surface:
        nonlocal bg_scaled_cache, bg_cache_key
        tw = max(1, int(round(WORLD_W * CAMERA_ZOOM)))
        th = max(1, int(round(WORLD_H * CAMERA_ZOOM)))
        key = (map_idx * 1000000 + proc_seed, tw * 100000 + th)
        if bg_scaled_cache is None or bg_cache_key != key:
            bg_scaled_cache = pygame.transform.smoothscale(cur_bg, (tw, th))
            bg_cache_key = key
        return bg_scaled_cache

    pos = pygame.Vector2(WORLD_W * 0.5, WORLD_H * 0.65)
    player_vel = pygame.Vector2(0.0, 0.0)
    view_w, view_h = w / CAMERA_ZOOM, arena_h / CAMERA_ZOOM
    cam = pygame.Vector2(pos.x - view_w * 0.5, pos.y - view_h * 0.5)
    angle = -math.pi * 0.5

    weapon_id = "rifle"
    hp = MAX_HP
    armor_charges = MAX_ARMOR_CHARGES
    medkits = 0
    kills = 0
    hit_flash = 0.0
    invuln_timer = 0.0
    surge_timer = 0.0
    recovery_timer = 0.0
    was_surging = False
    screen_shake = 0.0
    wave_banner_timer = 0.0
    anim_time = 0.0
    intro = True
    dead = False
    victory = False

    wall_hug_timer = 0.0
    arty_cd = 0.0
    arty_strikes: list[ArtyStrike] = []

    radio = RadioProp()
    radio_auto_cd = 0.0
    loot_drops: list[LootDrop] = []

    ammo = WEAPONS[weapon_id]["mag_size"]
    reserve_ammo = WEAPONS[weapon_id]["reserve_start"]
    fire_cd = reload_timer = recoil = spread_bloom = mg_sustain_spread = muzzle_timer = dry_fire_cd = lock_timer = 0.0
    reloading = aim_toggle = False
    bullets: list[list] = []
    casings: list[list] = []
    holes: list[tuple[float, float]] = []
    blood_pools: list[BloodPool] = []
    popups: list[RoflPopup] = []
    drones: list[KamikazeDrone] = []
    shrapnel: list[Shrapnel] = []
    blasts: list[BlastWave] = []
    wave = wave_spawn_remaining = 0
    wave_spawn_timer = next_wave_delay = 0.0
    saw_finger = False
    start_rect: pygame.Rect | None = None
    weapon_rects: dict[str, pygame.Rect] = {}
    menu_rect: pygame.Rect | None = None

    def add_popup(world_pt: pygame.Vector2, text: str, color: tuple[int, int, int]) -> None:
        popups.append(RoflPopup(world_pt, text, color))
        if len(popups) > MAX_POPUPS:
            popups.pop(0)

    def load_map(new_idx: int) -> None:
        nonlocal map_idx, proc_seed, cur_bg, covers, bg_scaled_cache, blood_pools, holes, casings, loot_drops, arty_strikes
        map_idx = new_idx % len(MAP_ORDER)
        proc_seed = random.randint(1000, 999999)
        cur_bg, covers = generate_procedural_map(MAP_ORDER[map_idx], proc_seed)
        bg_scaled_cache = None
        blood_pools, holes, casings, loot_drops, arty_strikes = [], [], [], [], []

    def equip_weapon(new_id: str) -> None:
        nonlocal weapon_id, ammo, reserve_ammo, reloading, reload_timer, fire_cd, lock_timer, mg_sustain_spread
        weapon_id = new_id
        mg_sustain_spread = 0.0
        ammo = WEAPONS[weapon_id]["mag_size"]
        reserve_ammo = WEAPONS[weapon_id]["reserve_start"]
        reloading = False
        reload_timer = fire_cd = lock_timer = 0.0

    def start_reload() -> None:
        nonlocal reloading, reload_timer, lock_timer, mg_sustain_spread
        if not reloading and ammo < WEAPONS[weapon_id]["mag_size"] and reserve_ammo > 0:
            reloading, reload_timer, lock_timer = True, WEAPONS[weapon_id]["reload_time"], 0.0
            mg_sustain_spread = 0.0

    def apply_damage(dmg: float, min_invuln: float = 0.12) -> None:
        nonlocal hp, armor_charges, dead, hit_flash, invuln_timer, surge_timer, recovery_timer, screen_shake
        if intro or dead or victory or invuln_timer > 0.0:
            return
        if random.random() < DODGE_CHANCE:
            invuln_timer = max(invuln_timer, DODGE_INVULN_DURATION)
            add_popup(pos + pygame.Vector2(0, -44), "УКЛОН!", (220, 232, 244))
            return
        final_dmg = dmg
        if armor_charges > 0:
            armor_charges -= 1
            final_dmg = dmg * (1.0 - ARMOR_DAMAGE_REDUCTION)
            sounds.play_armor_hit()
            add_popup(pos + pygame.Vector2(0, -56), f"БРОНЯ -70% ({armor_charges})", (206, 214, 224))
        else:
            sounds.play_hurt()
        hp = max(0.0, hp - final_dmg)
        hit_flash = 0.45
        invuln_timer = min_invuln
        screen_shake = max(screen_shake, 5.0)
        for _ in range(2):
            blood_pools.append(BloodPool(pos + pygame.Vector2(random.uniform(-22, 22), random.uniform(-22, 22)), random.uniform(10.0, 24.0), (135, 14, 18)))
        if len(blood_pools) > MAX_BLOOD_POOLS:
            del blood_pools[: len(blood_pools) - MAX_BLOOD_POOLS]
        add_popup(pos + pygame.Vector2(0, -40), f"-{int(round(final_dmg))} ХП", (255, 80, 80))
        if hp <= 0.0:
            dead = True
            move_stick.release()
            aim_stick.release()
        else:
            surge_timer = SURGE_DURATION
            recovery_timer = 0.0

    def detonate_arty(strike: ArtyStrike) -> None:
        nonlocal screen_shake
        screen_shake = max(screen_shake, 14.0)
        sounds.play_arty_impact()
        blasts.append(BlastWave(strike.pos, max_radius=strike.radius))
        if len(blasts) > MAX_BLASTS:
            del blasts[: len(blasts) - MAX_BLASTS]
        if strike.pos.distance_to(pos) <= strike.radius:
            apply_damage(ARTY_DAMAGE, min_invuln=0.18)
        for i in range(SHRAPNEL_COUNT + 4):
            if len(shrapnel) >= perf.shrapnel_cap:
                shrapnel.pop(0)
            ang = (math.tau * i) / (SHRAPNEL_COUNT + 4) + random.uniform(-0.2, 0.2)
            spd = random.uniform(SHRAPNEL_SPEED_MIN, SHRAPNEL_SPEED_MAX * 1.15)
            shrapnel.append(Shrapnel(strike.pos, pygame.Vector2(math.cos(ang), math.sin(ang)) * spd, damage=SHRAPNEL_DAMAGE))

    def spawn_drone_outside(wave_num: int) -> None:
        cap = min(MAX_ACTIVE_DRONES, wave_drone_cap(wave_num))
        if len(drones) >= cap:
            return
        side = random.choice(("top", "bottom", "left", "right"))
        out = 120.0
        sp = {
            "top": pygame.Vector2(random.uniform(-out, WORLD_W + out), -out),
            "bottom": pygame.Vector2(random.uniform(-out, WORLD_W + out), WORLD_H + out),
            "left": pygame.Vector2(-out, random.uniform(-out, WORLD_H + out)),
            "right": pygame.Vector2(WORLD_W + out, random.uniform(-out, WORLD_H + out)),
        }[side]
        drones.append(KamikazeDrone(sp, pos, wave_num))

    def wave_spawn_interval(wave_num: int) -> float:
        return max(0.75, 2.2 - wave_num * 0.12) * random.uniform(0.7, 1.3)

    def start_next_wave() -> None:
        nonlocal wave, wave_banner_timer, wave_spawn_remaining, wave_spawn_timer
        wave += 1
        wave_banner_timer = 1.8
        cap = wave_drone_cap(wave)
        total = cap + (1 if wave >= 6 else 0)
        spawn_drone_outside(wave)
        wave_spawn_remaining = max(0, total - 1)
        wave_spawn_timer = wave_spawn_interval(wave)

    def spawn_drone_loot(d_pos: pygame.Vector2) -> None:
        roll = random.random()
        if roll < AMMO_DROP_CHANCE:
            loot_drops.append(LootDrop(d_pos, "ammo", max(4, int(round(WEAPONS[weapon_id]["mag_size"] * 0.5)))))
        elif roll < AMMO_DROP_CHANCE + PLATE_DROP_CHANCE:
            loot_drops.append(LootDrop(d_pos, "plate", 1))
        elif roll < AMMO_DROP_CHANCE + PLATE_DROP_CHANCE + MEDKIT_DROP_CHANCE:
            loot_drops.append(LootDrop(d_pos, "medkit", 1))

    def detonate_drone(d_pos: pygame.Vector2, by_player: bool = False, blast_dmg: float = DRONE_BLAST_DAMAGE, shrap_dmg: float = SHRAPNEL_DAMAGE) -> None:
        nonlocal kills, screen_shake
        if by_player:
            kills += 1
            add_popup(d_pos, random.choice(("МИНУС ДРОН!", "БАНКА!", "В УТИЛЬ!", "КРАСИВО!")), (120, 255, 150))
            spawn_drone_loot(d_pos)
        screen_shake = max(screen_shake, 4.0)
        sounds.play_explosion(0.85)
        blasts.append(BlastWave(d_pos, max_radius=DRONE_DETONATE_RADIUS))
        if len(blasts) > MAX_BLASTS:
            del blasts[: len(blasts) - MAX_BLASTS]
        if d_pos.distance_to(pos) <= DRONE_DETONATE_RADIUS:
            apply_damage(blast_dmg, min_invuln=0.14)
        for i in range(SHRAPNEL_COUNT):
            if len(shrapnel) >= perf.shrapnel_cap:
                shrapnel.pop(0)
            ang = (math.tau * i) / SHRAPNEL_COUNT + random.uniform(-0.24, 0.24)
            spd = random.uniform(SHRAPNEL_SPEED_MIN, SHRAPNEL_SPEED_MAX)
            shrapnel.append(Shrapnel(d_pos, pygame.Vector2(math.cos(ang), math.sin(ang)) * spd, damage=shrap_dmg))

    def reset_run_state(rotate_map: bool, go_to_menu: bool) -> None:
        nonlocal hp, armor_charges, medkits, kills, hit_flash, invuln_timer, surge_timer, recovery_timer, was_surging
        nonlocal screen_shake, wave_banner_timer, dead, victory, intro, ammo, reserve_ammo, reloading, reload_timer
        nonlocal fire_cd, dry_fire_cd, lock_timer, mg_sustain_spread, pos, player_vel, aim_toggle, radio_auto_cd, menu_rect
        nonlocal bullets, casings, holes, blood_pools, popups, drones, shrapnel, blasts, loot_drops
        nonlocal wave, wave_spawn_remaining, wave_spawn_timer, next_wave_delay, wall_hug_timer, arty_cd, arty_strikes
        hp, armor_charges, medkits, kills = MAX_HP, MAX_ARMOR_CHARGES, 0, 0
        hit_flash = invuln_timer = surge_timer = recovery_timer = screen_shake = wave_banner_timer = 0.0
        wall_hug_timer = arty_cd = mg_sustain_spread = 0.0
        was_surging = dead = victory = aim_toggle = reloading = False
        intro = go_to_menu
        menu_rect = None
        move_stick.release()
        aim_stick.release()
        ammo, reserve_ammo = WEAPONS[weapon_id]["mag_size"], WEAPONS[weapon_id]["reserve_start"]
        reload_timer = fire_cd = dry_fire_cd = lock_timer = radio_auto_cd = 0.0
        radio.reset_held()
        loot_drops = []
        bullets = []
        casings = []
        holes = []
        drones = []
        shrapnel = []
        blasts = []
        blood_pools = []
        popups = []
        arty_strikes = []
        wave = wave_spawn_remaining = 0
        wave_spawn_timer = next_wave_delay = 0.0
        pos = pygame.Vector2(WORLD_W * 0.5, WORLD_H * 0.65)
        player_vel.update(0.0, 0.0)
        load_map(map_idx + 1 if rotate_map else map_idx)
        start_next_wave()

    def handle_down(pt: pygame.Vector2, pid) -> None:
        nonlocal aim_toggle
        if intro:
            for w_id, r in weapon_rects.items():
                if r.collidepoint(pt.x, pt.y):
                    equip_weapon(w_id)
                    return
            if start_rect is not None and start_rect.collidepoint(pt.x, pt.y):
                reset_run_state(rotate_map=False, go_to_menu=False)
            return
        if dead or victory:
            if menu_rect is not None and menu_rect.collidepoint(pt.x, pt.y):
                reset_run_state(rotate_map=True, go_to_menu=True)
            return
        if aim_btn.collidepoint(pt.x, pt.y):
            aim_toggle = not aim_toggle
        elif reload_btn.collidepoint(pt.x, pt.y):
            start_reload()
        elif not move_stick.press(pt, pid):
            aim_stick.press(pt, pid)

    start_next_wave()
    running = True
    while running:
        raw_dt = min(0.05, clock.tick(FPS) / 1000.0)
        anim_time += raw_dt
        perf.record_frame(raw_dt)
        hit_flash = max(0.0, hit_flash - raw_dt * 2.5)
        invuln_timer = max(0.0, invuln_timer - raw_dt)
        screen_shake = max(0.0, screen_shake - raw_dt * 36.0)
        wave_banner_timer = max(0.0, wave_banner_timer - raw_dt)
        dry_fire_cd = max(0.0, dry_fire_cd - raw_dt)
        arty_cd = max(0.0, arty_cd - raw_dt)
        w, h = screen.get_size()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.VIDEORESIZE:
                w, h = max(320, event.w), max(480, event.h)
                hud_h, arena_bottom, panel_h, joy_r, move_center, aim_center, aim_btn, reload_btn, move_bounds, aim_bounds, btn_h = build_layout(w, h)
                move_stick.set_geometry(move_center, joy_r, move_bounds)
                aim_stick.set_geometry(aim_center, joy_r, aim_bounds)
                arena_h = max(120, arena_bottom - hud_h)
            elif event.type == pygame.KEYDOWN:
                if intro:
                    for key_code, w_id in zip(WEAPON_KEYS, WEAPON_ORDER):
                        if event.key == key_code:
                            equip_weapon(w_id)
                            break
                    if event.key in (pygame.K_RETURN, pygame.K_SPACE):
                        reset_run_state(rotate_map=False, go_to_menu=False)
                elif dead or victory:
                    if event.key in (pygame.K_RETURN, pygame.K_SPACE, pygame.K_m, pygame.K_ESCAPE):
                        reset_run_state(rotate_map=True, go_to_menu=True)
                else:
                    if event.key == pygame.K_k:
                        apply_damage(25.0)
                    elif event.key == pygame.K_r:
                        start_reload()
                    elif event.key == pygame.K_q:
                        aim_toggle = not aim_toggle
                    elif event.key == pygame.K_o:
                        perf.force_step()
            elif event.type == pygame.FINGERDOWN:
                saw_finger = True
                handle_down(pygame.Vector2(event.x * w, event.y * h), f"f_{event.finger_id}")
            elif event.type == pygame.FINGERMOTION:
                move_stick.move(pygame.Vector2(event.x * w, event.y * h), f"f_{event.finger_id}")
                aim_stick.move(pygame.Vector2(event.x * w, event.y * h), f"f_{event.finger_id}")
            elif event.type == pygame.FINGERUP:
                move_stick.release(f"f_{event.finger_id}")
                aim_stick.release(f"f_{event.finger_id}")
            elif event.type == pygame.MOUSEBUTTONDOWN and not saw_finger:
                handle_down(pygame.Vector2(event.pos), "mouse")
            elif event.type == pygame.MOUSEMOTION and not saw_finger:
                move_stick.move(pygame.Vector2(event.pos), "mouse")
                aim_stick.move(pygame.Vector2(event.pos), "mouse")
            elif event.type == pygame.MOUSEBUTTONUP and not saw_finger:
                move_stick.release("mouse")
                aim_stick.release("mouse")

        active_gameplay = (not intro) and (not dead) and (not victory)
        w_cfg = WEAPONS[weapon_id]

        if active_gameplay:
            if surge_timer > 0.0:
                surge_timer = max(0.0, surge_timer - raw_dt)
            elif recovery_timer > 0.0:
                recovery_timer = max(0.0, recovery_timer - raw_dt)
            if was_surging and surge_timer <= 0.0:
                recovery_timer = RECOVERY_DURATION
        was_surging = surge_timer > 0.0

        surge_active = active_gameplay and surge_timer > 0.0
        recovery_active = active_gameplay and (not surge_active) and recovery_timer > 0.0
        speed_mult = SURGE_SPEED_MULT if surge_active else (RECOVERY_SPEED_MULT if recovery_active else 1.0)
        fire_mult = SURGE_FIRE_MULT if surge_active else (RECOVERY_FIRE_MULT if recovery_active else 1.0)

        if active_gameplay:
            radio_auto_cd = max(0.0, radio_auto_cd - raw_dt)
            if radio.state == "HELD" and radio_auto_cd <= 0.0 and drones:
                nearest = min(drones, key=lambda d: d.pos.distance_to(pos))
                if nearest.pos.distance_to(pos) <= RADIO_AUTO_THROW_RANGE:
                    radio_auto_cd = RADIO_AUTO_THROW_COOLDOWN
                    if random.random() < RADIO_AUTO_THROW_CHANCE:
                        radio.throw_from(pos, nearest.pos - pos)

            cap_now = min(MAX_ACTIVE_DRONES, wave_drone_cap(wave))
            if wave_spawn_remaining > 0:
                wave_spawn_timer -= raw_dt
                if wave_spawn_timer <= 0.0 and len(drones) < cap_now:
                    spawn_drone_outside(wave)
                    wave_spawn_remaining -= 1
                    wave_spawn_timer = wave_spawn_interval(wave)

            if len(drones) == 0 and wave_spawn_remaining == 0:
                if wave >= TARGET_WAVES:
                    victory = True
                    active_gameplay = False
                    move_stick.release()
                    aim_stick.release()
                    sounds.play_victory()
                else:
                    next_wave_delay += raw_dt
                    if next_wave_delay >= WAVE_CLEAR_DELAY:
                        next_wave_delay = 0.0
                        start_next_wave()
            else:
                next_wave_delay = 0.0

        keys = pygame.key.get_pressed()
        aim_vec = aim_stick.vector()
        aim_ratio = min(1.0, aim_vec.length())
        is_aiming = aim_toggle or keys[pygame.K_LSHIFT] or keys[pygame.K_RSHIFT]
        move_vec = pygame.Vector2(
            (1 if keys[pygame.K_d] or keys[pygame.K_RIGHT] else 0) - (1 if keys[pygame.K_a] or keys[pygame.K_LEFT] else 0),
            (1 if keys[pygame.K_s] or keys[pygame.K_DOWN] else 0) - (1 if keys[pygame.K_w] or keys[pygame.K_UP] else 0),
        )
        if move_vec.length_squared() == 0:
            move_vec = move_stick.vector()

        body_radius = SPRITE_RES * SPRITE_SCALE * 0.16
        moving_ratio = 0.0
        player_vel.update(0.0, 0.0)
        if active_gameplay and move_vec.length_squared() > 0:
            if move_vec.length() > 1.0:
                move_vec.normalize_ip()
            moving_ratio = move_vec.length()
            player_vel = move_vec * ((ADS_MOVE_SPEED if is_aiming else HIP_MOVE_SPEED) * speed_mult)
            pos += player_vel * raw_dt
            pos.x = max(WALL_THICKNESS + body_radius, min(WORLD_W - WALL_THICKNESS - body_radius, pos.x))
            pos.y = max(WALL_THICKNESS + body_radius, min(WORLD_H - WALL_THICKNESS - body_radius, pos.y))
            for cov in covers:
                resolve_circle_rect(pos, body_radius, cov.rect)

        if active_gameplay:
            if is_hugging_wall(pos, body_radius, covers):
                wall_hug_timer += raw_dt
                if wall_hug_timer >= WALL_HUG_GRACE_TIME and arty_cd <= 0.0:
                    target = pos + player_vel * 0.25
                    target.x = max(WALL_THICKNESS + 40, min(WORLD_W - WALL_THICKNESS - 40, target.x))
                    target.y = max(WALL_THICKNESS + 40, min(WORLD_H - WALL_THICKNESS - 40, target.y))
                    arty_strikes.append(ArtyStrike(target))
                    arty_cd = ARTY_COOLDOWN
                    sounds.play_arty_incoming()
                    add_popup(pos + pygame.Vector2(0, -64), "АРТУДАР!", (255, 85, 65))
            else:
                wall_hug_timer = max(0.0, wall_hug_timer - raw_dt * 1.8)

            kept_strikes: list[ArtyStrike] = []
            for strike in arty_strikes:
                strike.delay -= raw_dt
                if strike.delay <= 0.0:
                    detonate_arty(strike)
                else:
                    kept_strikes.append(strike)
            arty_strikes = kept_strikes

        if active_gameplay and radio.state == "GROUND" and pos.distance_to(radio.pos) <= RADIO_PICKUP_RADIUS:
            radio.reset_held()

        if active_gameplay and loot_drops:
            kept: list[LootDrop] = []
            for item in loot_drops:
                item.age += raw_dt
                item.ttl -= raw_dt
                if item.ttl <= 0.0:
                    continue
                if pos.distance_to(item.pos) <= LOOT_PICKUP_RADIUS:
                    if item.kind == "plate":
                        armor_charges = min(MAX_ARMOR_CHARGES, armor_charges + item.amount)
                        add_popup(pos + pygame.Vector2(0, -42), f"+{item.amount} БРОНЕПЛАСТИНА", (210, 224, 238))
                    elif item.kind == "medkit":
                        if hp < MAX_HP:
                            healed = min(MAX_HP - hp, MEDKIT_HEAL * item.amount)
                            hp += healed
                            add_popup(pos + pygame.Vector2(0, -42), f"+{int(round(healed))} ХП", (80, 245, 135))
                        else:
                            medkits += item.amount
                            add_popup(pos + pygame.Vector2(0, -42), f"+{item.amount} АПТЕЧКА", (80, 245, 135))
                    else:
                        reserve_ammo += item.amount
                        add_popup(pos + pygame.Vector2(0, -42), f"+{item.amount} ПАТРОНОВ", (250, 214, 96))
                else:
                    kept.append(item)
            loot_drops = kept

        arena_h = max(120, arena_bottom - hud_h)
        view_w, view_h = w / CAMERA_ZOOM, arena_h / CAMERA_ZOOM
        look_target = pos + pygame.Vector2(math.cos(angle), math.sin(angle)) * (135.0 if is_aiming else 65.0)
        raw_cam_x = look_target.x - view_w * 0.5
        raw_cam_y = look_target.y - (hud_h / CAMERA_ZOOM + view_h * 0.5)
        target_cam_x = (WORLD_W - view_w) * 0.5 if WORLD_W <= view_w else max(0.0, min(WORLD_W - view_w, raw_cam_x))
        target_cam_y = (WORLD_H - view_h) * 0.5 if WORLD_H <= view_h else max(0.0, min(WORLD_H - view_h, raw_cam_y))
        cam_smooth = 1.0 - math.exp(-11.0 * raw_dt)
        cam.x += (target_cam_x - cam.x) * cam_smooth
        cam.y += (target_cam_y - cam.y) * cam_smooth

        desired = (
            math.atan2(aim_vec.y, aim_vec.x)
            if aim_ratio > 0.14
            else (math.atan2(move_vec.y, move_vec.x) if moving_ratio > 0.05 and not aim_toggle else angle)
        )
        diff = normalize_angle(desired - angle)
        turn_step = (ADS_TURN_SPEED if is_aiming else HIP_TURN_SPEED) * raw_dt
        angle = desired if abs(diff) <= turn_step else normalize_angle(angle + math.copysign(turn_step, diff))

        fire_cd = max(0.0, fire_cd - raw_dt * fire_mult)
        muzzle_timer = max(0.0, muzzle_timer - raw_dt)
        recoil = max(0.0, recoil - raw_dt * 20.0)
        spread_bloom = max(0.0, spread_bloom - (ADS_RECOIL_DECAY if is_aiming else HIP_RECOIL_DECAY) * raw_dt)

        reload_phase = 0
        reload_progress = 0.0
        if reloading and active_gameplay:
            reload_timer -= raw_dt
            reload_progress = 1.0 - max(0.0, reload_timer) / max(0.01, w_cfg["reload_time"])
            reload_phase = 1 if reload_progress < 0.62 else 2
            if reload_timer <= 0.0:
                needed = min(w_cfg["mag_size"] - ammo, reserve_ammo)
                ammo += needed
                reserve_ammo -= needed
                reloading, reload_phase, reload_progress = False, 0, 0.0

        fire_held = active_gameplay and (
            keys[pygame.K_SPACE] or (aim_stick.active_id is not None and aim_ratio > 0.45) or (aim_toggle and aim_ratio > 0.15)
        )
        if weapon_id == "mg" and fire_held and not reloading and ammo > 0:
            mg_sustain_spread = min(MG_SUSTAIN_SPREAD_MAX, mg_sustain_spread + MG_SUSTAIN_SPREAD_RATE * raw_dt)
        else:
            mg_sustain_spread = max(0.0, mg_sustain_spread - MG_SUSTAIN_SPREAD_DECAY * raw_dt)

        lock_delay = w_cfg["lock_delay"]
        if lock_delay > 0.0 and active_gameplay and (not reloading) and ammo > 0:
            on_line = any(point_segment_dist_sq(d.pos, pos, pos + pygame.Vector2(math.cos(angle), math.sin(angle)) * 950.0) <= (DRONE_HIT_RADIUS + 28.0) ** 2 for d in drones)
            if fire_held or (weapon_id != "shotgun" and on_line):
                lock_timer = min(lock_delay, lock_timer + raw_dt)
            else:
                lock_timer = 0.0 if weapon_id == "shotgun" else max(0.0, lock_timer - raw_dt * 1.4)
            ready_to_fire = fire_held and (lock_timer >= lock_delay)
        else:
            lock_timer = 0.0
            ready_to_fire = True

        want_fire = fire_held and ready_to_fire
        if fire_held and not reloading and ammo <= 0 and dry_fire_cd <= 0.0:
            dry_fire_cd = DRY_FIRE_COOLDOWN
            sounds.play_dry_fire()
            if reserve_ammo > 0:
                start_reload()
        elif want_fire and not reloading and fire_cd <= 0.0 and ammo > 0:
            ammo -= 1
            fire_cd, muzzle_timer = w_cfg["fire_interval"], 0.055
            if weapon_id == "shotgun":
                lock_timer = 0.0
            sounds.play_fire(weapon_id, w_cfg["volume"])
            fwd = pygame.Vector2(math.cos(angle), math.sin(angle))
            right = pygame.Vector2(-math.sin(angle), math.cos(angle))
            muzzle = pos + fwd * (32 * SPRITE_SCALE) + right * (2 * SPRITE_SCALE)
            base_spread = w_cfg["ads_spread"] if is_aiming else w_cfg["hip_spread"]
            sustain_add = mg_sustain_spread if weapon_id == "mg" else 0.0
            spread = base_spread + sustain_add + (ADS_MOVE_SPREAD if is_aiming else HIP_MOVE_SPREAD) * moving_ratio + spread_bloom
            spd = BULLET_SPEED * w_cfg["speed_mult"]
            for _ in range(w_cfg["pellets"]):
                shot_ang = angle + random.gauss(0.0, spread * 0.48)
                bullets.append([muzzle, pygame.Vector2(math.cos(shot_ang), math.sin(shot_ang)) * spd, 1.3, MAX_RICOCHETS, w_cfg["damage"]])
            spread_bloom = min(ADS_RECOIL_MAX if is_aiming else HIP_RECOIL_MAX, spread_bloom + (ADS_RECOIL_STEP if is_aiming else HIP_RECOIL_STEP))
            if perf.casings_cap > 0:
                casings.append([pos + fwd * 14 + right * 16, right * random.uniform(70, 120), 1.0])
                if len(casings) > perf.casings_cap:
                    del casings[: len(casings) - perf.casings_cap]
            if ammo == 0 and reserve_ammo > 0:
                start_reload()

        if active_gameplay:
            hit_r2 = (DRONE_HIT_RADIUS + 8.0) ** 2
            next_bullets = []
            for p, v, l, bounces, dmg in bullets:
                nl = l - raw_dt
                if nl <= 0 or v.length_squared() < 16.0:
                    continue
                prev_p, np = pygame.Vector2(p), p + v * raw_dt
                if not (-160 <= np.x <= WORLD_W + 160 and -160 <= np.y <= WORLD_H + 160):
                    continue
                consumed = False
                for d in drones[:]:
                    d.notice_bullet(prev_p, np, v, covers)
                    if point_segment_dist_sq(d.pos, prev_p, np) <= hit_r2:
                        d.hp -= dmg
                        if d.hp <= 0.0:
                            drones.remove(d)
                            detonate_drone(d.pos, by_player=True, blast_dmg=d.blast_damage, shrap_dmg=d.shrapnel_damage)
                        consumed = True
                        break
                if consumed:
                    continue
                for cov in covers:
                    hit_c, h_pt, normal = segment_rect_hit(prev_p, np, cov.rect)
                    if not hit_c:
                        continue
                    holes.append((h_pt.x, h_pt.y))
                    cov.punch_hole(h_pt)
                    v_dir = safe_normalize(v)
                    if cov.penetrable and random.random() < CRATE_PENETRATION_CHANCE:
                        next_bullets.append([h_pt + v_dir * 16.0, v * CRATE_PENETRATION_MULT, nl * 0.85, bounces, dmg])
                    elif cov.has_hole_near(h_pt) and random.random() < COVER_HOLE_PASSTHROUGH_CHANCE:
                        next_bullets.append([h_pt + v_dir * 28.0, v * 0.82, nl * 0.85, bounces, dmg])
                    elif bounces > 0 and random.random() < 0.65:
                        next_bullets.append([h_pt + normal * 5.0, v.reflect(normal) * RICOCHET_SPEED_MULT, nl, bounces - 1, dmg])
                    consumed = True
                    break
                if not consumed:
                    next_bullets.append([np, v, nl, bounces, dmg])
            bullets = next_bullets
            if len(holes) > MAX_HOLES:
                del holes[: len(holes) - MAX_HOLES]

            body_r2 = (body_radius + 6.0) ** 2
            if radio.state == "THROWN":
                prev_r = pygame.Vector2(radio.pos)
                next_r = radio.pos + radio.vel * raw_dt
                radio.angle += radio.spin * raw_dt
                radio.vel *= max(0.0, 1.0 - RADIO_DRAG * raw_dt)
                hit_drone = False
                for d in drones[:]:
                    if point_segment_dist_sq(d.pos, prev_r, next_r) <= (RADIO_HIT_RADIUS + 12.0) ** 2:
                        drones.remove(d)
                        detonate_drone(d.pos, by_player=True, blast_dmg=d.blast_damage, shrap_dmg=d.shrapnel_damage)
                        radio.state = "GROUND"
                        radio.vel.update(0, 0)
                        hit_drone = True
                        break
                if not hit_drone:
                    radio.pos = next_r
                    if radio.vel.length() < 45.0:
                        radio.state = "GROUND"
                        radio.vel.update(0, 0)

            next_drones = []
            for d in drones:
                if d.update(raw_dt, pos, player_vel, covers, drones, add_popup):
                    detonate_drone(d.pos, by_player=False, blast_dmg=d.blast_damage, shrap_dmg=d.shrapnel_damage)
                else:
                    next_drones.append(d)
            drones = next_drones

            next_shrapnel = []
            for s in shrapnel:
                s.life -= raw_dt
                if s.life <= 0.0:
                    continue
                prev_p = pygame.Vector2(s.pos)
                np = s.pos + s.vel * raw_dt
                s.vel *= max(0.0, 1.0 - 1.3 * raw_dt)
                if not (0 <= np.x <= WORLD_W and 0 <= np.y <= WORLD_H):
                    continue
                if not dead and (np - pos).length_squared() <= body_r2:
                    apply_damage(s.damage, min_invuln=0.14)
                    continue
                hit_wall = False
                for cov in covers:
                    hit_c, h_pt, normal = segment_rect_hit(prev_p, np, cov.rect)
                    if hit_c:
                        hit_wall = True
                        if s.bounces > 0:
                            s.pos = h_pt + normal * 5.0
                            s.vel = s.vel.reflect(normal) * 0.62
                            s.bounces -= 1
                            next_shrapnel.append(s)
                        break
                if not hit_wall:
                    s.pos = np
                    next_shrapnel.append(s)
            shrapnel = next_shrapnel

            next_blasts = []
            for b in blasts:
                b.life -= raw_dt
                if b.life > 0.0:
                    b.radius = 16.0 + (b.max_radius - 16.0) * (1.0 - b.life / b.max_life)
                    next_blasts.append(b)
            blasts = next_blasts

            casings = [[p + v * raw_dt, v * 0.88, l - raw_dt] for p, v, l in casings if l - raw_dt > 0]

        next_popups = []
        for pop in popups:
            pop.life -= raw_dt
            pop.pos.y -= 34.0 * raw_dt
            if pop.life > 0.0:
                next_popups.append(pop)
        popups = next_popups

        sounds.update_buzz(drones, pos, active_gameplay, raw_dt)
        sounds.update_music(active_gameplay, intro)

        shake_offset = pygame.Vector2(random.uniform(-screen_shake, screen_shake), random.uniform(-screen_shake, screen_shake)) if screen_shake > 0.35 else pygame.Vector2(0, 0)
        cur_map_id = MAP_ORDER[map_idx]

        arena_rect = pygame.Rect(0, hud_h, w, arena_h)
        screen.set_clip(arena_rect)
        screen.fill(MAP_META[cur_map_id]["bg"], arena_rect)
        view_rect = pygame.Rect(cam.x - 40, cam.y - 40, view_w + 80, view_h + 80)

        bg_scaled = get_bg_scaled()
        blit_x = int(round(-cam.x * CAMERA_ZOOM + shake_offset.x))
        blit_y = int(round(hud_h - cam.y * CAMERA_ZOOM + shake_offset.y))
        screen.blit(bg_scaled, (blit_x, blit_y))

        cam_hud = pygame.Vector2(cam.x - shake_offset.x / CAMERA_ZOOM, cam.y - (hud_h + shake_offset.y) / CAMERA_ZOOM)
        for pool in blood_pools:
            if view_rect.collidepoint(pool.pos.x, pool.pos.y):
                sp = world_to_screen(pool.pos, cam_hud)
                rw, rh = max(6, int(round(pool.radius * pool.rx_scale * CAMERA_ZOOM))), max(6, int(round(pool.radius * pool.ry_scale * CAMERA_ZOOM)))
                pygame.draw.ellipse(screen, pool.color, (int(round(sp.x - rw)), int(round(sp.y - rh)), rw * 2, rh * 2))

        for cov in covers:
            cov.draw(screen, cam_hud, view_rect)
        for item in loot_drops:
            item.draw(screen, cam_hud, view_rect)
        radio.draw(screen, cam_hud, view_rect)
        for strike in arty_strikes:
            strike.draw(screen, cam_hud)
        for b in blasts:
            sp = world_to_screen(b.pos, cam_hud)
            r_px = max(4, int(round(b.radius * CAMERA_ZOOM)))
            pygame.draw.circle(screen, (255, 120, 25), (int(round(sp.x)), int(round(sp.y))), r_px, 6)
        for p, _, _ in casings:
            if view_rect.collidepoint(p.x, p.y):
                sp = world_to_screen(p, cam_hud)
                pygame.draw.circle(screen, (232, 190, 72), (int(round(sp.x)), int(round(sp.y))), 3)
        for p, v, _, _, _ in bullets:
            p1 = world_to_screen(p, cam_hud)
            p0 = p1 - safe_normalize(v) * (18 * CAMERA_ZOOM)
            pygame.draw.line(screen, (255, 178, 45), (int(round(p0.x)), int(round(p0.y))), (int(round(p1.x)), int(round(p1.y))), 4)
        for s in shrapnel:
            p1 = world_to_screen(s.pos, cam_hud)
            p0 = p1 - safe_normalize(s.vel) * (14 * CAMERA_ZOOM)
            pygame.draw.line(screen, (255, 92, 64), (int(round(p0.x)), int(round(p0.y))), (int(round(p1.x)), int(round(p1.y))), 3)
        for d in drones:
            d.draw(screen, cam_hud)

        rot_idx = int(round((math.degrees(angle) % 360.0) / 10.0)) % 36
        sp_pos = world_to_screen(pos, cam_hud)
        cx_p, cy_p = int(round(sp_pos.x)), int(round(sp_pos.y))
        if reloading and active_gameplay:
            ring_r = max(28, int(round(body_radius * 2.2 * CAMERA_ZOOM)))
            ring_rect = pygame.Rect(cx_p - ring_r, cy_p - ring_r, ring_r * 2, ring_r * 2)
            pygame.draw.circle(screen, (20, 26, 34), (cx_p, cy_p), ring_r, 6)
            pygame.draw.circle(screen, (220, 230, 240), (cx_p, cy_p), ring_r, 2)
            prog = max(0.0, min(1.0, reload_progress))
            if prog > 0.0:
                arc_col = (90, 240, 140) if prog >= 0.85 else (255, 210, 70)
                pygame.draw.arc(screen, arc_col, ring_rect, math.pi * 0.5, math.pi * 0.5 - prog * math.tau, 6)
        s_spr = soldier_cache[(weapon_id, 1 if armor_charges > 0 else 0)][reload_phase][rot_idx]
        screen.blit(s_spr, s_spr.get_rect(center=(cx_p, cy_p)))

        for pop in popups:
            sp = world_to_screen(pop.pos, cam_hud)
            ptxt = popup_font.render(pop.text, True, pop.color)
            screen.blit(ptxt, ptxt.get_rect(center=(int(round(sp.x)), int(round(sp.y)))))

        if not intro:
            hp_ratio = max(0.0, min(1.0, hp / MAX_HP))
            bar_rect = pygame.Rect(0, hud_h, w, 24)
            pygame.draw.rect(screen, (24, 14, 16), bar_rect)
            if hp_ratio > 0:
                pygame.draw.rect(screen, (255, int(35 + 135 * hp_ratio), int(25 + 25 * hp_ratio)), (0, hud_h, int(round(w * hp_ratio)), 24))
            pygame.draw.line(screen, OUTLINE, (0, hud_h + 24), (w, hud_h + 24), 2)
            hp_txt = hp_center_font.render(f"ХП: {int(hp)}/{int(MAX_HP)}  •  БРОНЯ: {armor_charges}/{MAX_ARMOR_CHARGES}", True, (255, 255, 255))
            screen.blit(hp_txt, hp_txt.get_rect(center=bar_rect.center))

        if active_gameplay and (wall_hug_timer > 0.35 or arty_strikes):
            warn_txt = (
                f"АРТУДАР ПО СТЕНАМ! {max(0.0, WALL_HUG_GRACE_TIME - wall_hug_timer):.1f}с"
                if wall_hug_timer < WALL_HUG_GRACE_TIME
                else "СНАРЯД В ВОЗДУХЕ — ОТХОДИ!"
            )
            ws = hud_font.render(warn_txt, True, (255, 235, 190))
            wr = pygame.Rect(w // 2 - ws.get_width() // 2 - 16, hud_h + 72, ws.get_width() + 32, 30)
            pygame.draw.rect(screen, (145, 24, 24), wr, border_radius=8)
            pygame.draw.rect(screen, (255, 190, 80), wr, width=2, border_radius=8)
            screen.blit(ws, ws.get_rect(center=wr.center))

        if wave_banner_timer > 0.0 and active_gameplay:
            wb = hud_font.render(f"ВОЛНА {wave} ИЗ {TARGET_WAVES} (ЛИМ:{wave_drone_cap(wave)})  •  {MAP_META[cur_map_id]['name']} #{proc_seed}", True, (255, 224, 110))
            pygame.draw.rect(screen, (28, 34, 42), (w // 2 - wb.get_width() // 2 - 14, hud_h + 38, wb.get_width() + 28, 28), border_radius=7)
            screen.blit(wb, (w // 2 - wb.get_width() // 2, hud_h + 42))

        if hit_flash > 0.05:
            pygame.draw.rect(screen, (225, 35, 35), arena_rect, width=10)
        screen.set_clip(None)

        # HUD
        pygame.draw.rect(screen, PANEL_BG, (0, 0, w, hud_h))
        pygame.draw.line(screen, PANEL_LINE, (0, hud_h), (w, hud_h), 3)
        st_ammo = f"РЕЛОАД {reload_timer:.1f}с" if reloading else f"{w_cfg['name']}: {ammo}/{reserve_ammo}"
        screen.blit(hud_font.render(st_ammo, True, (185, 42, 42) if (ammo == 0 and reserve_ammo == 0) else TEXT_MAIN), (18, 14))
        screen.blit(sub_font.render(f"{MAP_META[cur_map_id]['name']}  ХП:{int(hp)}  БР:{armor_charges}  АПТ:{medkits}  В:{wave}/{TARGET_WAVES}  ДР:{len(drones)}/{wave_drone_cap(wave)}  СБИТО:{kills}", True, TEXT_MUTED), (18, 45))
        p_surf = sub_font.render(f"FPS:{perf.fps_avg:.0f} (1%:{perf.fps_1pct_low:.0f}) {perf.avg_ms:.1f}ms", True, (28, 118, 64) if perf.fps_avg >= 45 else (185, 48, 38))
        screen.blit(p_surf, (w - p_surf.get_width() - 16, 14))

        # Нижняя панель с плавающими стиками
        pygame.draw.rect(screen, PANEL_BG, (0, arena_bottom, w, panel_h))
        pygame.draw.line(screen, PANEL_LINE, (0, arena_bottom), (w, arena_bottom), 3)
        for r, lbl, bg, act in (
            (aim_btn, "ПРИЦЕЛ" if is_aiming else "ОТ БЕДРА", (34, 118, 190) if is_aiming else (68, 86, 112), is_aiming),
            (reload_btn, "РЕЛОАД", (56, 68, 88), reloading),
        ):
            pygame.draw.rect(screen, bg, r, border_radius=12)
            pygame.draw.rect(screen, (255, 225, 110) if act else (35, 42, 54), r, width=2, border_radius=12)
            txt = btn_font.render(lbl, True, (255, 255, 255))
            screen.blit(txt, txt.get_rect(center=r.center))

        pygame.draw.line(screen, PANEL_LINE, (w // 2, move_bounds.top + 8), (w // 2, h - 10), 2)
        m_hint = joy_font.render("ХОД (ЛЮБАЯ ТОЧКА)", True, TEXT_MUTED)
        a_hint = joy_font.render("ОГОНЬ (ЛЮБАЯ ТОЧКА)", True, (185, 38, 38))
        screen.blit(m_hint, m_hint.get_rect(center=(move_bounds.centerx, move_bounds.top + 18)))
        screen.blit(a_hint, a_hint.get_rect(center=(aim_bounds.centerx, aim_bounds.top + 18)))

        if move_stick.active_id is not None:
            pygame.draw.circle(screen, (226, 232, 240), (int(round(move_stick.center.x)), int(round(move_stick.center.y))), int(round(move_stick.radius)))
            pygame.draw.circle(screen, (148, 163, 184), (int(round(move_stick.center.x)), int(round(move_stick.center.y))), int(round(move_stick.radius)), 4)
            pygame.draw.circle(screen, (55, 68, 56), (int(round(move_stick.knob.x)), int(round(move_stick.knob.y))), 32)

        if aim_stick.active_id is not None:
            pygame.draw.circle(screen, (254, 226, 226), (int(round(aim_stick.center.x)), int(round(aim_stick.center.y))), int(round(aim_stick.radius)))
            pygame.draw.circle(screen, (220, 70, 70), (int(round(aim_stick.center.x)), int(round(aim_stick.center.y))), int(round(aim_stick.radius)), 4)
            pygame.draw.circle(screen, (195, 38, 38) if fire_held else (224, 72, 72), (int(round(aim_stick.knob.x)), int(round(aim_stick.knob.y))), 32)

        start_rect = menu_rect = None
        weapon_rects = {}
        if intro:
            start_rect, weapon_rects = draw_intro_screen(screen, w, h, weapon_id, MAP_META[cur_map_id]["name"], anim_time, dead_font, intro_sub_font, btn_font, stat_font)
        elif dead:
            menu_rect = draw_end_screen(screen, w, h, "ПОРАЖЕНИЕ", f"Сбито дронов: {kills}  •  Волна: {wave}/{TARGET_WAVES}", (110, 8, 8, 210), dead_font, intro_sub_font, btn_font)
        elif victory:
            menu_rect = draw_end_screen(screen, w, h, "ПОБЕДА! ОПОРНИК ЗАЩИЩЁН", f"Все {TARGET_WAVES} волн отбиты  •  Сбито: {kills}", (14, 48, 24, 215), dead_font, intro_sub_font, btn_font)

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()
