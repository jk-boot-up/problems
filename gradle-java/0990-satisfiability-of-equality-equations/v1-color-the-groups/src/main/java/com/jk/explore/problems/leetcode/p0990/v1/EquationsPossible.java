package com.jk.explore.problems.leetcode.p0990.v1;

import java.util.ArrayList;
import java.util.List;

public class EquationsPossible {

    public boolean equationsPossible(String[] equations) {
        List<List<Integer>> next = new ArrayList<>();
        for (int i = 0; i < 26; i++) next.add(new ArrayList<>());
        for (String e : equations) {
            if (e.charAt(1) == '!') continue;
            next.get(e.charAt(0) - 'a').add(e.charAt(3) - 'a');
            next.get(e.charAt(3) - 'a').add(e.charAt(0) - 'a');
        }
        int[] color = new int[26];
        for (int i = 0; i < 26; i++) paint(next, color, i, i + 1);
        for (String e : equations)
            if (e.charAt(1) == '!' && color[e.charAt(0) - 'a'] == color[e.charAt(3) - 'a']) return false;
        return true;
    }

    private void paint(List<List<Integer>> next, int[] color, int node, int c) {
        if (color[node] != 0) return;
        color[node] = c;
        for (int to : next.get(node)) paint(next, color, to, c);
    }
}
