package com.jk.explore.problems.leetcode.p0721.v1;

import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Collections;
import java.util.Deque;
import java.util.List;

public class AccountsMerge {

    public List<List<String>> accountsMerge(List<List<String>> accounts) {
        MyHashMap<String, List<String>> graph = new MyHashMap<>();
        for (List<String> account : accounts) {
            String first = account.get(1);
            for (String email : account.subList(1, account.size())) {
                graph.computeIfAbsent(first, k -> new ArrayList<>()).add(email);
                graph.computeIfAbsent(email, k -> new ArrayList<>()).add(first);
            }
        }
        MyHashSet<String> seen = new MyHashSet<>();
        List<List<String>> merged = new ArrayList<>();
        for (List<String> account : accounts) {
            if (!seen.add(account.get(1))) continue;
            List<String> emails = new ArrayList<>();
            Deque<String> stack = new ArrayDeque<>(List.of(account.get(1)));
            while (!stack.isEmpty()) {
                String email = stack.pop();
                emails.add(email);
                for (String next : graph.get(email)) if (seen.add(next)) stack.push(next);
            }
            Collections.sort(emails);
            emails.addFirst(account.getFirst());
            merged.add(emails);
        }
        return merged;
    }
}
