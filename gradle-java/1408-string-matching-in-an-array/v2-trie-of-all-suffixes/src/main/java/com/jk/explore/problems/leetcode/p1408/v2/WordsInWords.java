package com.jk.explore.problems.leetcode.p1408.v2;

import java.util.ArrayList;
import java.util.List;

public class WordsInWords {

    private static class Node {
        final Node[] next = new Node[26];
        int visits;
    }

    public List<String> stringMatching(String[] words) {
        Node root = new Node();
        for (String word : words) {
            for (int from = 0; from < word.length(); from++) {
                Node node = root;
                for (int i = from; i < word.length(); i++) {
                    int c = word.charAt(i) - 'a';
                    if (node.next[c] == null) node.next[c] = new Node();
                    node = node.next[c];
                    node.visits++;
                }
            }
        }
        List<String> out = new ArrayList<>();
        for (String word : words) {
            Node node = root;
            for (char c : word.toCharArray()) node = node.next[c - 'a'];
            if (node.visits > 1) out.add(word);
        }
        return out;
    }
}
