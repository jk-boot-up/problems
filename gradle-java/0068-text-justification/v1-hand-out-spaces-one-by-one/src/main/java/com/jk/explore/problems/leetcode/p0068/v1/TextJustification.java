package com.jk.explore.problems.leetcode.p0068.v1;

import java.util.ArrayList;
import java.util.List;

public class TextJustification {

    public List<String> fullJustify(String[] words, int maxWidth) {
        List<String> lines = new ArrayList<>();
        List<StringBuilder> line = new ArrayList<>();
        int letters = 0;
        for (String word : words) {
            if (letters + line.size() + word.length() > maxWidth) {
                int gaps = Math.max(1, line.size() - 1);
                for (int i = 0; i < maxWidth - letters; i++) line.get(i % gaps).append(' ');
                lines.add(String.join("", line));
                line.clear();
                letters = 0;
            }
            line.add(new StringBuilder(word));
            letters += word.length();
        }
        String last = String.join(" ", line);
        lines.add(last + " ".repeat(maxWidth - last.length()));
        return lines;
    }
}
