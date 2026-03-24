import os
import json
from typing import List, Dict

class DAOGovernance:
    def __init__(self, config_file: str):
        self.config = self._load_config(config_file)
        self.members: List[str] = self.config['members']
        self.proposals: List[Dict] = []
        self.votes: Dict[str, Dict[str, bool]] = {}

    def _load_config(self, config_file: str) -> Dict:
        with open(config_file, 'r') as f:
            return json.load(f)

    def submit_proposal(self, proposal: Dict) -> None:
        self.proposals.append(proposal)
        for member in self.members:
            self.votes[member] = {proposal['id']: False}

    def vote(self, member: str, proposal_id: str, support: bool) -> None:
        if member not in self.members:
            raise ValueError(f'Member {member} is not part of the DAO')
        if proposal_id not in [p['id'] for p in self.proposals]:
            raise ValueError(f'Proposal {proposal_id} does not exist')
        self.votes[member][proposal_id] = support

    def tally_votes(self, proposal_id: str) -> bool:
        yes_votes = 0
        no_votes = 0
        for member, votes in self.votes.items():
            if votes[proposal_id]:
                yes_votes += 1
            else:
                no_votes += 1
        return yes_votes > no_votes

    def execute_proposal(self, proposal_id: str) -> None:
        if self.tally_votes(proposal_id):
            proposal = next(p for p in self.proposals if p['id'] == proposal_id)
            print(f'Executing proposal: {proposal['title']}')
            # Execute proposal logic here
        else:
            print(f'Proposal {proposal_id} did not pass')
