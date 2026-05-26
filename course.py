def total_xp(level, xp_to_add):
    current_xp=level*100
    xp_to_add=current_xp+xp_to_add
    return xp_to_add

def take_magic_damage(health, resist, amp, spell_power):
    return health+resist-(amp*spell_power)

def unlock_achievement(before_xp, ach_xp, ach_name):
    total_xp=before_xp+ach_xp
    achievement=f"Achievement Unlocked: {ach_name}"
    return total_xp,achievement

def create_stats_message(strength, wisdom, dexterity):
    total = strength + wisdom + dexterity
    msg = f"You have {strength} strength, {wisdom} wisdom, and {dexterity} dexterity for a total of {total} stats."
    return msg

def calculate_damage(sword, arrow, spear, dagger, fireball):
    total_damage = sword+arrow+spear+dagger+fireball
    average_damage = total_damage/5
    return total_damage, average_damage


# 7//2 -> floor division - floor(7/2)->floor(3.5)->3
# 4**5 -> exponential power - (4)^5->1024
# 16e3 -> scientific notation - 16000.0
# 7.1e-2 ->                     071
# the exponent following the e specifies how many places to move the decimal: right when the exponent is positive, left when it's negative.
# num = 16_000
# print(num)
#  Prints 16000

# num = 16_000_000
# print(num)
# Prints 16000000
# print(0b0001) -> 0b for binary system - Prints 1



def update_player_score(current_score, increment):
  current_score=current_score+increment
  return current_score

def get_hurt(current_health, damage):
    current_health-=damage
    return current_health

def max_players_on_server():
  small_server=1.024e18
  medium_server=1.024e19
  large_server=1.024e20 
  return small_server,medium_server,large_server


can_create_guild = 0b1000
can_review_guild = 0b0100
can_delete_guild = 0b0010
can_edit_guild = 0b0001


def get_create_bits(user_permissions):
    return user_permissions&can_create_guild


def get_review_bits(user_permissions):
    return user_permissions&can_review_guild


def get_delete_bits(user_permissions):
    return user_permissions&can_delete_guild


def get_edit_bits(user_permissions):
    return user_permissions&can_edit_guild

def calculate_guild_perms(glorfindel, galadriel, elendil, elrond):
    return glorfindel|galadriel|elendil|elrond

# def main():
#     calculate_dps(8_000_000, 45)
#     calculate_dps(10_000_000, 49)


# # Don't edit below this line


# def calculate_dps(damage, time):
#     dps = damage / time
#     print(f"Damage per second: {dps}")
#     print("=====================================")


# main()

def binary_string_to_int(num_servers, num_players, num_admins):
    num_servers_int=int(num_servers,2)
    num_players_int=int(num_players,2)
    num_admins_int=int(num_admins,2)
    return num_servers_int,num_players_int,num_admins_int

def player_1_wins(player_1_score, player_2_score):
    return player_1_score>player_2_score

def compare_heights(edward_height, alphonse_height, winry_height, mustang_height):
    is_mustang_edward_same=mustang_height==edward_height
    is_alphonse_edward_same=edward_height==alphonse_height
    is_winry_alphonse_same=alphonse_height==winry_height
    return is_mustang_edward_same,is_alphonse_edward_same,is_winry_alphonse_same

def can_withstand_blow(hero_armor, enemy_damage):
    return hero_armor>=enemy_damage

def print_status(player_health):
    if player_health<=0:
        print("dead")
    print("status check complete")
    pass


# Don't edit below this line


def test(health):
    print(f"Player Health: {health}")
    print("Checking status...")
    print_status(health)
    print("=====================================")


# def main():
#     test(0)
#     test(5)
#     test(-1)
#     test(3)


# main()

def check_swords_for_army(number_of_swords, number_of_soldiers):
    if number_of_soldiers==number_of_swords:
        return "correct amount"
    return "incorrect amount"

def player_status(health):
    if health<=0:
        return "dead"
    elif health<=5:
        return "injured"
    else:
        return "healthy"

# def check_high_score(current_player_name, high_scoring_player_name):
#     if current_player_name==high_scoring_player_name:
#         return "You are the highest scoring player!"
#     else:
#         return "You are not the highest scoring player!"

def check_high_score(player_name, high_scoring_player_name, low_scoring_player_name):
    if player_name==high_scoring_player_name:
        return "high"
    elif player_name==low_scoring_player_name:
        return "low"
    else:
        return "neither"

def does_attack_hit(attack_roll, armor_class):
    return (attack_roll==20) or (attack_roll!=1 and attack_roll>=armor_class)

def should_serve_customer(customer_age, on_break, time):
    return customer_age>=21 and (not on_break) and (time>=5 and time<=10)

def check_mount_rental(time_used, time_purchased):
    if time_used>=time_purchased:
        return "overtime charged"
    return "no charges yet"

def combat_evaluation(player_power, enemy_defense):
    advantage, disadvantage, evenly_matched = False, False, False

    if player_power>enemy_defense:
        advantage=True
    elif player_power==enemy_defense:
        evenly_matched=True
    else:
        disadvantage=True

    return advantage, disadvantage, evenly_matched

def print_numbers():
    for i in range(0,200):
        print(i)


# Don't edit below this line


# def test():
#     print("Printing numbers from 0 to 199:")
#     print_numbers()
#     print("=====================================")


# def main():
#     test()


# main()

def print_numbers_from_five_to(end):
    for i in range(5, end):
        print(i)


# Don't edit below this line


# def test(end):
#     print(f"Using input end: {end}")
#     print(f"Printing numbers from 5 to {end - 1}:")
#     print_numbers_from_five_to(end)
#     print("=====================================")


# def main():
#     test(16)
#     test(6)
#     test(11)


# main()

def count_down(start, end):
    for i in range(start, end,-1):
        print(i)


# Don't edit below this line


# def test(start, end):
#     print(f"Using inputs start: {start} and end: {end}")
#     print(f"Printing numbers from {start} to {end + 1}:")
#     count_down(start, end)
#     print("=====================================")


# def main():
#     test(10, 0)
#     test(20, 10)
#     test(15, 11)


# main()

def sum_of_numbers(start, end):
    total = 0
    for i in range(start, end):
        total += i
    return total

def sum_of_odd_numbers(end):
    total = 0
    for i in range(1, end,2):
        total += i
    return total

def regenerate(current_health, max_health, enemy_distance):
    while current_health<max_health and enemy_distance>3:
        current_health+=1
        enemy_distance-=2

    return current_health

def award_enchantments(start, end, step):
    counter=0
    for quest_number in range(start, end, step):
        counter+=1
        if counter<3:
            continue
        enchantment_strength = quest_number * 5
        print(
            f"Enchantment of strength {enchantment_strength} awarded for completing {quest_number} quests!"
        )
        counter=0


# Don't touch below this line


# def test(start, end, step):
#     print(f"Testing with quests {start} through {end - 1}:")
#     award_enchantments(start, end, step)
#     print("========================================")


# def main():
#     test(1, 11, 1)
#     test(20, 24, 1)
#     test(10, 12, 1)
#     test(11, 19, 1)

# main()

def check_defense(attack_strength, min_enchantment, max_enchantment):
    for enchantment_strength in range(min_enchantment, max_enchantment + 1):
        print(
            f"Comparing attack strength {attack_strength} to enchantment strength {enchantment_strength}."
        )

        if enchantment_strength >= attack_strength:
            print("Attack blocked!")
            break


# Don't touch below this line


# def test(attack_strength, min_enchantment, max_enchantment):
#     print(
#         f"Testing attack strength {attack_strength} vs. enchantment strengths {min_enchantment}–{max_enchantment}:"
#     )
#     check_defense(attack_strength, min_enchantment, max_enchantment)
#     print("========================================")


# def main():
#     test(5, 8, 12)
#     test(8, 6, 10)
#     test(10, 5, 8)
#     test(7, 4, 7)


# main()

def countdown_to_start():
    for i in range(10,1,-1):
        print(f"{i}...")
    print("1...Fight!")


# Don't edit below this line


# def test():
#     print("Counting down to match start:")
#     countdown_to_start()
#     print("=====================================")


# def main():
#     test()


# main()

def calculate_experience_points(level):
    total_xp=0
    for i in range(1,level):
        total_xp+=(5*i)
    return total_xp

def meditate(mana, max_mana, num_potions):
    while mana<max_mana and num_potions!=0:
        mana+=1
        num_potions-=1
    return mana,num_potions

def get_inventory():
    return [
        "Healing Potion",
          "Leather Scraps", 
          "Iron Helmet",
          "Shortsword"
            ]


# Don't edit below this line


# def test():
#     inventory = get_inventory()
#     print(f"Inventory contains: {inventory}")
#     print("=====================================")


# def main():
#     test()


# main()

def get_leather_scraps():
    inventory = [
        "Healing Potion",
        "Leather Scraps",
        "Iron Helmet",
        "Bread",
        "Shortsword",
    ]

    item_index = 1

    return inventory[item_index]

def get_last_index(inventory):
    return len(inventory)-1

def smelt_ore(inventory):
    if inventory[1]=="Iron Ore":
        inventory[1]="Iron Bar"
    return inventory

def generate_user_list(num_of_users):
    player_ids = []

    for i in range(0, num_of_users):
        player_ids.append(i)

    return player_ids

def clear_inventory():
    inventory = [
        "Healing Potion",
        "Iron Bar",
        "Kite Shield",
        "Shortsword",
        "Leather Scraps",
        "Tattered Cloth",
    ]

    print(f"inventory: {inventory}")

    # don't touch above this line

    for i in range(0, len(inventory)):
        # ?
        item=inventory.pop()
        # don't touch below this line
        print(f"Selling: {item}")
        print(f"inventory: {inventory}")


# def test():
#     clear_inventory()
#     print("=====================================")


# def main():
#     test()


# main()

def get_item_counts(items):
    potion_count = 0
    bread_count = 0
    shortsword_count = 0

    # don't touch above this line

    for i in range(0, len(items)):
        if items[i]=="Potion":
            potion_count+=1
        elif items[i]=="Bread":
            bread_count+=1
        elif items[i]=="Shortsword":
            shortsword_count+=1


    # don't touch below this line

    return potion_count, bread_count, shortsword_count

def contains_leather_scraps(items):
    found = False

    # don't touch above this line
    for item in items:
        if item=="Leather Scraps":
            found=True
            return found

    # don't touch below this line

    return found

def check_character_levels():
    old_character_levels = [1, 42, 43, 53, 12, 3, 32, 34, 54, 32, 43]
    new_character_levels = [1, 42, 45, 54, 12, 3, 32, 38, 54, 32, 42]

    # don't touch above this line

    for i in range(0, len(old_character_levels)):
       if old_character_levels[i]<new_character_levels[i]:
           print(i)
           


# don't touch below this line


# def test():
#     print("Character level increased at indexes:")
#     check_character_levels()
#     print("=====================================")


# def main():
#     test()


# main()

def find_max(nums):
    max_so_far = float("-inf")
    for num in nums:
        max_so_far=max(max_so_far,num)
    return max_so_far

def get_odd_numbers(num):
    odd_numbers = []

    for i in range(0, num):
        # don't touch above this line
        if i%2!=0:
            odd_numbers.append(i)

    # don't touch below this line

    return odd_numbers

def get_champion_slices(champions):
    return champions[2:],champions[:len(champions)-1],champions[::2]

def concatenate_favorites(favorite_weapons, favorite_armor, favorite_items):
    return favorite_weapons+favorite_armor+favorite_items

def is_top_weapon(weapon):
    top_weapons = [
        "sword of justice",
        "sword of slashing",
        "stabby daggy",
        "great axe",
        "silver bow",
        "spellbook",
        "spiked knuckles",
    ]

    return weapon in top_weapons

def trim_strongholds(strongholds):
    del strongholds[:1]
    del strongholds[len(strongholds)-2:len(strongholds)]

def get_heroes():
    heroes = [
        ("Glorfindel",
        2093,
        True),
        ("Gandalf",
        1054,
        False),
        ("Gimli",
        389,
        False),
       ("Aragorn",
        87,
        False),
    ]

    return heroes

def get_first_item(items):
    if len(items)==0:
        return "ERROR"
    return items[0]

def reverse_list(items):
    index_1,index_2=0,len(items)-1
    while index_1<index_2:
        temp=items[index_2]
        items[index_2]=items[index_1]
        items[index_1]=temp
        index_1+=1
        index_2-=1
    return items

def filter_messages(messages):
    filtered_messages,dang_counts=[],[]
    for message in messages:
        index,counter=0,0
        split_message=message.split()
        while index<len(split_message):
            if split_message[index]=="dang":
                del split_message[index:index+1]
                counter+=1
            else:
                index+=1
        filtered_message=" ".join(split_message)
        filtered_messages.append(filtered_message)
        dang_counts.append(counter)


    return filtered_messages,dang_counts

def get_even_and_odd_teams(players):
    return players[::2],players[1::2]

def check_ingredient_match(recipe, inventory):
    missing_ingredients=[]
    for item in recipe:
        if item not in inventory:
            missing_ingredients.append(item)
    return (1-float(len(missing_ingredients))/len(recipe))*100,missing_ingredients

# def get_character_record(name, server, level, rank):
#     return {
#         "name":name,
#         "server":server,
#         "level":level,
#         "rank":rank,
#         "id":f"{name}#{server}"
#     }

def get_character_record(name, server, level, rank):
    return {
        "name": name,
        "server": server,
        "level": level,
        "rank": rank,
    }

def count_enemies(enemy_names):
    enemies_dict = {}
    for enemy_name in enemy_names:
        if enemy_name in enemies_dict:
            enemies_dict[enemy_name] += 1
        else:
            enemies_dict[enemy_name] = 1
    return enemies_dict

def get_most_common_enemy(enemies_dict):
    most_common_enemy=None
    current_highest_count=float("-inf")
    for enemy in enemies_dict:
        if current_highest_count<enemies_dict[enemy]:
            current_highest_count=enemies_dict[enemy]
            most_common_enemy=enemy
    
    return most_common_enemy

def get_quest_status(progress):
    return progress["quests"]["bridge_run"]["status"]

def merge(dict1, dict2):
    merged_dictionary={}
    for key in dict1:
        merged_dictionary[key]=dict1[key]
    for key in dict2:
        merged_dictionary[key]=dict2[key]
    return merged_dictionary

def remove_duplicates(spells):
    spells_set=set()
    spells_list=[]
    for spell in spells:
        spells_set.add(spell)
    for spell in spells_set:
        spells_list.append(spell)
    return spells_list


# def remove_duplicates(spells):
#     spells_set=set(spells)
#     return list(spells_set)

def count_vowels(text):
    vowels=["a","e","i","o","u","A","E","I","O","U"]
    vowel_set=set()
    count=0
    for character in text:
        if character in vowels:
            vowel_set.add(character)
            count+=1
    return count,vowel_set

def find_missing_ids(first_ids, second_ids):
    return set(first_ids)-set(second_ids)

# def main():
#     try:
#         print(get_player_record(1))
#         print(get_player_record(2))
#         print(get_player_record(3))
#         print(get_player_record(4))
#         print(get_player_record(5))
#     except Exception as e:
#         print(e)


# Don't edit below this line


# def get_player_record(player_id):
#     if player_id == 1:
#         return {"name": "Slayer", "level": 128}
#     if player_id == 2:
#         return {"name": "Dorgoth", "level": 300}
#     if player_id == 3:
#         return {"name": "Saruman", "level": 4000}
#     if player_id == 5:
#         return {"name": "Gandalf", "level": 5000}
#     raise Exception("player id not found")


# main()

# def get_player_record(player_id):
#     if player_id == 1:
#         return {"name": "Slayer", "level": 128}
#     if player_id == 2:
#         return {"name": "Dorgoth", "level": 300}
#     if player_id == 3:
#         return {"name": "Saruman", "level": 4000}
#     raise Exception("player id not found")

def process_player_record(player_id):
    try:
        return get_player_record(player_id)
    except IndexError:
        return "index is too high"
    except Exception as e:
        return e

# Don't edit below this line

def get_player_record(player_id):
    if player_id < 0:
        raise Exception("negative ids not allowed")
    players = [
        {"name": "Slayer", "level": 128},
        {"name": "Dorgoth", "level": 300},
        {"name": "Saruman", "level": 4000},
    ]
    return players[player_id]

def purchase_item(price, gold_available):
    if price>gold_available:
        raise Exception("not enough gold")
    return gold_available-price

character_name: str = "Gandalf"
character_level: int = 80
character_health: float = 99.5
has_magic = True

def get_character_status(name: str, level:int, health:float, has_magic:bool):
    status = f"{name} is level {level} with {health} HP"

    if has_magic:
        status += ", and can cast spells"
    else:
        status += ", and cannot cast spells"

    return status

def get_item_description(item_name: str, damage: int, is_magical: bool) -> str:
    description = f"{item_name} deals {damage} damage"

    if is_magical:
        description += " and glows with arcane power"
    else:
        description += " and has no magical properties"

    return description

def get_greeting(player_name: str) -> str:
    return f"Welcome to Fantasy Quest, {player_name}!"

def get_unique_items(inventory : list[str]) ->set[str]:
    unique_items = set()

    for item in inventory:
        unique_items.add(item)

    return unique_items

def get_item_count(item_counts:dict[str,int], item_name:str)->int:
    if item_name in item_counts:
        return item_counts[item_name]
    return 0

# here tuple[str,int] represents the first value being a string and the second value being a int
def get_loot_drop(enemy_level:int)->tuple[str,int]:
    if enemy_level > 10:
        return "Emerald Brome", 1

    return "Smokestone Chip", 3

def get_reward_summary(items: list[str], item_counts: dict[str,int]) -> tuple[str,int]:
    total_items = 0

    for count in item_counts.values():
        total_items += count

    first_item = items[0]
    return first_item, total_items

def summon_mount(has_mount :bool, distance:int)->None|str:
    if not has_mount:
        return None

    if distance > 420:
        return None

    return "Battle Horse"

def summarize_quest_rewards(
    completed_quests: list[str], quest_rewards: dict[str, int]
) -> list[tuple[str, int]]:
    summary: list[tuple[str, int]] = []

    for quest_name in completed_quests:
        if quest_name in quest_rewards:
            quest_xp = quest_rewards[quest_name]
            summary.append((quest_name,quest_xp))

    return summary

def number_sum(n: int) -> int:
    if n<1:
        return 0
    return int(n*(n+1)/2)

def find_min(nums: list[int]) -> int | float:
    current_smallest: float = float("inf")
    for num in nums:
        if num<current_smallest:
            current_smallest=num

    return current_smallest

def remove_nonints(nums: list[object]) -> list[int]:
    list_of_ints=[]
    for num in nums:
        if type(num)==int:
            list_of_ints.append(num)
    return list_of_ints

def factorial(num: int) -> int:
    if num==0:
        return 1
    factorial=1
    while num!=1:
        factorial*=num
        num-=1
    return factorial

def area_sum(rectangles: list[dict[str, int]]) -> int:
    area_sum=0

    for rectangle in rectangles:
        height=rectangle["height"]
        width=rectangle["width"]
        area_sum+=(height*width)
    return area_sum

def divide_list(nums: list[int], divisor: int) -> list[float]:
    
    divided_list=[]
    for num in nums:
        divided_list.append(num/divisor)
    return divided_list

def join_strings(strings: list[str]) -> str:
    concatenated_string=""
    for i in range(0,len(strings)) :
        if i==len(strings)-1:
            concatenated_string+=strings[i]
        else:
            concatenated_string+=f"{strings[i]},"

    return concatenated_string

def avg_luck_boost(luck_boosts: list[int]) -> float:
    if len(luck_boosts)==0:
        return 0.0
    total = 0
    for boost in luck_boosts:
        total += boost
    return total / len(luck_boosts)
