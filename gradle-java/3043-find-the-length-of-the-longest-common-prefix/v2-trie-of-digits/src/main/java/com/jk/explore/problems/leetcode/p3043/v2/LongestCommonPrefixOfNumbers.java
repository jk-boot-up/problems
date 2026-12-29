package com.jk.explore.problems.leetcode.p3043.v2;

import java.util.*;

public class LongestCommonPrefixOfNumbers {

    private static class Node {
        final Node[] next = new Node[10];
    }

    public int longestCommonPrefix(int[] arr1, int[] arr2) {
        Node root = new Node();
        for (int x : arr1) {
            Node at = root;
            for (char c : String.valueOf(x).toCharArray()) {
                if (at.next[c - '0'] == null) at.next[c - '0'] = new Node();
                at = at.next[c - '0'];
            }
        }
        int best = 0;
        for (int y : arr2) {
            Node at = root;
            int depth = 0;
            for (char c : String.valueOf(y).toCharArray()) {
                at = at.next[c - '0'];
                if (at == null) break;
                depth++;
            }
            best = Math.max(best, depth);
        }
        return best;
    }
}
