package com.jk.explore.problems.leetcode.p2193.v2;

import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Deque;
import java.util.List;

public class PalindromeMoves {

    public int minMovesToMakePalindrome(String s) {
        int n = s.length(), place = 0;
        List<Deque<Integer>> at = new ArrayList<>();
        for (int c = 0; c < 26; c++) at.add(new ArrayDeque<>());
        for (int i = 0; i < n; i++) at.get(s.charAt(i) - 'a').add(i);
        int[] target = new int[n];
        Arrays.fill(target, -1);
        for (int i = 0; i < n; i++) {
            if (target[i] >= 0) continue;
            Deque<Integer> same = at.get(s.charAt(i) - 'a');
            same.pollFirst();
            if (same.isEmpty()) target[i] = n / 2;
            else {
                target[i] = place;
                target[same.pollLast()] = n - 1 - place++;
            }
        }
        int[] tree = new int[n + 1];
        int moves = 0;
        for (int i = 0; i < n; i++) {
            moves += i; // all earlier ones, minus those with a smaller target
            for (int k = target[i] + 1; k > 0; k &= k - 1) moves -= tree[k];
            for (int k = target[i] + 1; k <= n; k += k & -k) tree[k]++;
        }
        return moves;
    }
}
