import re

def is_valid_name(name):
    pattern = r'^[a-zA-ZÀ-ÿ\s\'-]+$'
    return bool(re.match(pattern, name)) and 2 <= len(name) <= 50

def abbreviate_name(first_name, last_name):
    last_name_parts = last_name.split(' ')
    abbreviated_parts = []
    
    for part in last_name_parts:
        if len(part) <= 2:
            abbreviated_parts.append(part.upper())
        else:
            abbreviated_parts.append(part[:2].upper() + '.')
    
    abbreviated = ' '.join(abbreviated_parts)
    return f'{first_name} {abbreviated}'

def get_automatic_role_abbreviation(role_name):
    lower_role_name = role_name.lower()
    
    if 'server booster' in lower_role_name or 'booster' in lower_role_name:
        return 'S.B'
    
    if 'membro do canal' in lower_role_name or 'membro canal' in lower_role_name:
        return 'M.C'
    
    if 'moderador' in lower_role_name or 'mod' in lower_role_name:
        return 'MOD'
    
    if 'vip' in lower_role_name:
        return 'VIP'
    
    if 'suporte' in lower_role_name or 'support' in lower_role_name:
        return 'SUP'
    
    return None

def calculate_tickets(member, bonus_roles, tag_enabled, server_tag, tag_quantity=1):
    tickets = {
        'base': 1,
        'roles': {},
        'tag': 0
    }
    
    for role_id, role_data in bonus_roles.items():
        if any(str(role.id) == str(role_id) for role in member.roles):
            tickets['roles'][str(role_id)] = role_data['quantity']
    
    if tag_enabled and server_tag:
        display_name = member.nick or member.name
        if server_tag in display_name:
            tickets['tag'] = tag_quantity
    
    return tickets

def get_total_tickets(tickets):
    total = tickets.get('base', 1)
    
    for quantity in tickets.get('roles', {}).values():
        total += quantity
    
    total += tickets.get('tag', 0)
    
    return total

def format_tickets_list(tickets, role_abbreviations=None, bonus_roles=None):
    ticket_list = ['1 ficha base']
    
    for role_id, quantity in tickets.get('roles', {}).items():
        role_id_str = str(role_id)
        role_name = 'cargo'
        
        # Tenta pegar abreviação ou nome do cargo
        if role_abbreviations and role_id_str in role_abbreviations:
            role_name = role_abbreviations[role_id_str]
        elif bonus_roles and role_id_str in bonus_roles:
            abbr = get_automatic_role_abbreviation(bonus_roles[role_id_str]['name'])
            if abbr:
                role_name = abbr
            else:
                role_name = bonus_roles[role_id_str]['name']
        
        for i in range(quantity):
            ticket_list.append(f'1 ficha ({role_name})')
    
    tag_count = tickets.get('tag', 0)
    if tag_count > 0:
        for i in range(tag_count):
            ticket_list.append('1 ficha (TAG)')
    
    return ticket_list

def format_participant_with_abbreviations(participant, role_abbreviations, bonus_roles, include_tag=False):
    abbreviated = abbreviate_name(participant['firstName'], participant['lastName'])
    lines = [abbreviated]
    
    role_ids = list(participant['tickets'].get('roles', {}).keys())
    for role_id in role_ids:
        role_id_str = str(role_id)
        
        # Tenta pegar abreviação personalizada primeiro
        abbr = role_abbreviations.get(role_id_str)
        
        # Se não tiver, tenta pegar abreviação automática
        if not abbr and role_id_str in bonus_roles:
            abbr = get_automatic_role_abbreviation(bonus_roles[role_id_str]['name'])
        
        # Se ainda não tiver, usa as primeiras letras do nome do cargo
        if not abbr and role_id_str in bonus_roles:
            role_name = bonus_roles[role_id_str]['name']
            words = role_name.split()
            if len(words) == 1:
                abbr = role_name[:3].upper()
            else:
                abbr = ''.join(word[0].upper() for word in words if word)
        
        if abbr:
            quantity = participant['tickets']['roles'][role_id]
            # Adiciona uma linha para cada ficha do cargo
            for _ in range(quantity):
                lines.append(f'{abbreviated} {abbr}')
    
    if include_tag and participant['tickets'].get('tag', 0) > 0:
        tag_quantity = participant['tickets']['tag']
        # Adiciona uma linha para cada ficha de TAG
        for _ in range(tag_quantity):
            lines.append(f'{abbreviated} TAG')
    
    return lines
