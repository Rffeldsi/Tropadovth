import json
import os
from datetime import datetime

class Database:
    def __init__(self):
        self.data_dir = 'data'
        self.config_file = os.path.join(self.data_dir, 'config.json')
        self.participants_file = os.path.join(self.data_dir, 'participants.json')
        self.blacklist_file = os.path.join(self.data_dir, 'blacklist.json')
        
        if not os.path.exists(self.data_dir):
            os.makedirs(self.data_dir)
        
        self.config = self.load_config()
        self.participants = self.load_participants()
        self.blacklist = self.load_blacklist()
    
    def load_config(self):
        if os.path.exists(self.config_file):
            with open(self.config_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {
            'hashtag': None,
            'hashtagLocked': False,
            'bonusRoles': {},
            'roleAbbreviations': {},
            'tagEnabled': False,
            'serverTag': None,
            'tagQuantity': 1,
            'protectedChannelId': None
        }
    
    def save_config(self):
        with open(self.config_file, 'w', encoding='utf-8') as f:
            json.dump(self.config, f, indent=2, ensure_ascii=False)
    
    def load_participants(self):
        if os.path.exists(self.participants_file):
            with open(self.participants_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {}
    
    def save_participants(self):
        with open(self.participants_file, 'w', encoding='utf-8') as f:
            json.dump(self.participants, f, indent=2, ensure_ascii=False)
    
    def load_blacklist(self):
        if os.path.exists(self.blacklist_file):
            with open(self.blacklist_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        return []
    
    def save_blacklist(self):
        with open(self.blacklist_file, 'w', encoding='utf-8') as f:
            json.dump(self.blacklist, f, indent=2, ensure_ascii=False)
    
    def set_hashtag(self, hashtag):
        self.config['hashtag'] = hashtag
        self.save_config()
    
    def lock_hashtag(self):
        self.config['hashtagLocked'] = True
        self.save_config()
    
    def add_bonus_role(self, role_id, role_name, quantity, abbreviation=None):
        self.config['bonusRoles'][str(role_id)] = {'name': role_name, 'quantity': quantity}
        if abbreviation:
            self.config['roleAbbreviations'][str(role_id)] = abbreviation
        self.save_config()
    
    def remove_bonus_role(self, role_id):
        role_id = str(role_id)
        if role_id in self.config['bonusRoles']:
            del self.config['bonusRoles'][role_id]
        if role_id in self.config['roleAbbreviations']:
            del self.config['roleAbbreviations'][role_id]
        self.save_config()
    
    def set_tag_enabled(self, enabled, tag=None, quantity=1):
        self.config['tagEnabled'] = enabled
        self.config['serverTag'] = tag
        self.config['tagQuantity'] = quantity
        self.save_config()
    
    def set_protected_channel(self, channel_id):
        self.config['protectedChannelId'] = str(channel_id) if channel_id else None
        self.save_config()
    
    def add_participant(self, user_id, first_name, last_name, hashtag, message_id):
        self.participants[str(user_id)] = {
            'userId': str(user_id),
            'firstName': first_name,
            'lastName': last_name,
            'fullName': f'{first_name} {last_name}',
            'hashtag': hashtag,
            'messageId': str(message_id),
            'registeredAt': datetime.now().isoformat(),
            'tickets': {'base': 1, 'roles': {}, 'tag': 0}
        }
        self.save_participants()
    
    def update_tickets(self, user_id, tickets):
        user_id = str(user_id)
        if user_id in self.participants:
            self.participants[user_id]['tickets'] = tickets
            self.save_participants()
    
    def remove_participant(self, user_id):
        user_id = str(user_id)
        if user_id in self.participants:
            del self.participants[user_id]
            self.save_participants()
    
    def get_participant(self, user_id):
        return self.participants.get(str(user_id))
    
    def get_all_participants(self):
        return list(self.participants.values())
    
    def is_registered(self, user_id):
        return str(user_id) in self.participants
    
    def is_name_taken(self, first_name, last_name):
        full_name = f'{first_name} {last_name}'.lower()
        for p in self.participants.values():
            if p['fullName'].lower() == full_name:
                return True
        return False
    
    def clear_participants(self):
        self.participants = {}
        self.save_participants()
    
    def clear_all(self):
        self.participants = {}
        self.config = {
            'hashtag': None,
            'hashtagLocked': False,
            'bonusRoles': {},
            'roleAbbreviations': {},
            'tagEnabled': False,
            'serverTag': None,
            'tagQuantity': 1,
            'protectedChannelId': None
        }
        self.save_participants()
        self.save_config()
    
    def add_to_blacklist(self, user_id, username, reason):
        self.blacklist.append({
            'userId': str(user_id),
            'username': username,
            'reason': reason,
            'addedAt': datetime.now().isoformat()
        })
        self.save_blacklist()
    
    def remove_from_blacklist(self, user_id):
        self.blacklist = [u for u in self.blacklist if u['userId'] != str(user_id)]
        self.save_blacklist()
    
    def is_blacklisted(self, user_id):
        return any(u['userId'] == str(user_id) for u in self.blacklist)
    
    def get_statistics(self):
        participants = self.get_all_participants()
        total_participants = len(participants)
        total_tickets = 0
        tickets_by_role = {}
        tickets_by_tag = 0
        
        for p in participants:
            tickets = p['tickets']
            total_tickets += tickets['base']
            
            for role_id, quantity in tickets.get('roles', {}).items():
                role_name = self.config['bonusRoles'].get(role_id, {}).get('name', role_id)
                tickets_by_role[role_name] = tickets_by_role.get(role_name, 0) + 1
                total_tickets += quantity
            
            if tickets.get('tag', 0) > 0:
                tickets_by_tag += 1
                total_tickets += tickets['tag']
        
        return {
            'totalParticipants': total_participants,
            'totalTickets': total_tickets,
            'ticketsByRole': tickets_by_role,
            'ticketsByTag': tickets_by_tag
        }

db = Database()
