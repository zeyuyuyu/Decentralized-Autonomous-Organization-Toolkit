import os
import json
from typing import List, Dict

class DAOGovernance:
    def __init__(self, config_file: str):
        with open(config_file, 'r') as f:
            self.config = json.load(f)
        
        self.members: List[str] = self.config['members']
        self.voting_threshold: float = self.config['voting_threshold']
        self.proposals: List[Dict] = []

    def submit_proposal(self, proposal: Dict):
        self.proposals.append(proposal)

    def vote_on_proposal(self, proposal_id: int, voter: str, vote: bool):
        proposal = self.proposals[proposal_id]
        if voter in self.members:
            proposal['votes'][voter] = vote
            if self._check_voting_threshold(proposal):
                self._execute_proposal(proposal)
                self.proposals.remove(proposal)

    def _check_voting_threshold(self, proposal: Dict) -> bool:
        total_votes = sum(proposal['votes'].values())
        yes_votes = sum(v for v in proposal['votes'].values() if v)
        return yes_votes / total_votes >= self.voting_threshold

    def _execute_proposal(self, proposal: Dict):
        print(f'Executing proposal: {proposal['title']}')
        os.system(proposal['command'])
