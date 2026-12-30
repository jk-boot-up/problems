package com.jk.explore.problems.leetcode.p1002.v1;

import java.util.ArrayList;
import java.util.List;

public class CommonCharacters {

    public List<String> commonChars(String[] words) {
        StringBuilder[] rest = new StringBuilder[words.length];
        for (int i = 0; i < words.length; i++) rest[i] = new StringBuilder(words[i]);
        List<String> out = new ArrayList<>();
        for (char c : words[0].toCharArray()) {
            String letter = String.valueOf(c);
            boolean everywhere = true;
            for (StringBuilder r : rest) {
                int at = r.indexOf(letter);
                if (at < 0) everywhere = false;
                else r.deleteCharAt(at);
            }
            if (everywhere) out.add(letter);
        }
        return out;
    }
}
