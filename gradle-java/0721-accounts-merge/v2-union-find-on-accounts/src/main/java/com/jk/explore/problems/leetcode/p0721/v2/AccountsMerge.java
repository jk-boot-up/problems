package com.jk.explore.problems.leetcode.p0721.v2;

import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

public class AccountsMerge {

    public List<List<String>> accountsMerge(List<List<String>> accounts) {
        int n = accounts.size();
        int[] parent = new int[n];
        for (int i = 0; i < n; i++) parent[i] = i;
        MyHashMap<String, Integer> owner = new MyHashMap<>();
        for (int i = 0; i < n; i++) {
            for (String email : accounts.get(i).subList(1, accounts.get(i).size())) {
                Integer first = owner.putIfAbsent(email, i);
                if (first != null) parent[find(parent, i)] = find(parent, first);
            }
        }
        List<List<String>> groups = new ArrayList<>();
        for (int i = 0; i < n; i++) groups.add(new ArrayList<>());
        for (String email : owner.keys()) groups.get(find(parent, owner.get(email))).add(email);
        List<List<String>> merged = new ArrayList<>();
        for (int i = 0; i < n; i++) {
            List<String> emails = groups.get(i);
            if (emails.isEmpty()) continue;
            Collections.sort(emails);
            emails.addFirst(accounts.get(i).getFirst());
            merged.add(emails);
        }
        return merged;
    }

    private int find(int[] parent, int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }
}
