433. Minimum Genetic Mutation
A gene string can be represented by an 8-character long string, with choices from 'A', 'C', 'G', and 'T'.

Suppose we need to investigate a mutation from a gene string startGene to a gene string endGene where one mutation is defined as one single character changed in the gene string.

For example, "AACCGGTT" --> "AACCGGTA" is one mutation.
There is also a gene bank bank that records all the valid gene mutations. A gene must be in bank to make it a valid gene string.

Given the two gene strings startGene and endGene and the gene bank bank, return the minimum number of mutations needed to mutate from startGene to endGene. If there is no such a mutation, return -1.

Note that the starting point is assumed to be valid, so it might not be included in the bank.

 

Example 1:

Input: startGene = "AACCGGTT", endGene = "AACCGGTA", bank = ["AACCGGTA"]
Output: 1
Example 2:

Input: startGene = "AACCGGTT", endGene = "AAACGGTA", bank = ["AACCGGTA","AACCGCTA","AAACGGTA"]
Output: 2


SOLUTION:-
from collections import deque

class Solution:
    def minMutation(
        self,
        startGene: str,
        endGene: str,
        bank: list[str]
    ) -> int:

        if startGene == endGene:
            return 0

        bank = set(bank)

        if endGene not in bank:
            return -1

        chk = ['A','C','G','T']

        q = deque()
        visited = set()

        q.append((startGene, 0))
        visited.add(startGene)

        while q:

            s,c = q.popleft()

            if s == endGene:
                return c

            for i in chk:

                for j in range(len(s)):

                    if s[j] == i:
                        continue

                    ns = s[:j] + i + s[j+1:]

                    if ns not in visited and ns in bank:

                        visited.add(ns)

                        q.append((ns, c+1))

        return -1