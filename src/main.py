import os
import json
from typing import List, Dict

class DAOGovernance:
    def __init__(self, config_path: str):
        with open(config_path, 'r') as f:
            self.config = json.load(f)
        
        self.members: List[Dict[str, str]] = self.config['members']
        self.proposals: List[Dict[str, str]] = self.config['proposals']
        self.voting_power: Dict[str, int] = {member['address']: member['voting_power'] for member in self.members}
        
    def submit_proposal(self, proposal: Dict[str, str]) -> bool:
        self.proposals.append(proposal)
        return True
    
    def vote_on_proposal(self, address: str, proposal_id: str, vote: str) -> bool:
        for proposal in self.proposals:
            if proposal['id'] == proposal_id:
                if address in self.voting_power:
                    if vote in ['yes', 'no', 'abstain']:
                        proposal['votes'][vote] += self.voting_power[address]
                        return True
                    else:
                        return False
                else:
                    return False
        return False
    
    def tally_votes(self, proposal_id: str) -> Dict[str, int]:
        for proposal in self.proposals:
            if proposal['id'] == proposal_id:
                return proposal['votes']
        return {}
    
    def execute_proposal(self, proposal_id: str) -> bool:
        for proposal in self.proposals:
            if proposal['id'] == proposal_id:
                if proposal['votes']['yes'] > proposal['votes']['no']:
                    # Execute proposal logic here
                    print(f'Executing proposal: {proposal["title"]}')
                    return True
                else:
                    return False
        return False