package com.jk.explore.problems.leetcode.p0022.v1;

import java.util.ArrayList;
import java.util.List;

public class GenerateParentheses {

    public List<String> generateParenthesis(int n) {
        List<String> out = new ArrayList<>();
        build(new char[2 * n], 0, out);
        return out;
    }

    private void build(char[] text, int i, List<String> out) {
        if (i == text.length) {
            if (balanced(text)) out.add(new String(text));
            return;
        }
        for (char c : new char[]{'(', ')'}) {
            text[i] = c;
            build(text, i + 1, out);
        }
    }

    private boolean balanced(char[] text) {
        int open = 0;
        for (char c : text) {
            open += c == '(' ? 1 : -1;
            if (open < 0) return false;
        }
        return open == 0;
    }
}
