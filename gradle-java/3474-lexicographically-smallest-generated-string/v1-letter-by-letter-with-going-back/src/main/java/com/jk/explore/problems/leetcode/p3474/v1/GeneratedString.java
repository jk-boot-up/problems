package com.jk.explore.problems.leetcode.p3474.v1;

import java.util.List;
import java.util.TreeSet;

public class GeneratedString {

    public String generateString(String str1, String str2) {
        StringBuilder word = new StringBuilder();
        return extend(word, str1, str2) ? word.toString() : "";
    }

    private boolean extend(StringBuilder word, String str1, String str2) {
        int place = word.length(), m = str2.length();
        if (place >= m) {
            int i = place - m;
            if (word.substring(i).equals(str2) != (str1.charAt(i) == 'T')) return false;
        }
        if (place == str1.length() + m - 1) return true;
        TreeSet<Character> letters = new TreeSet<>(List.of('a', 'b'));
        for (int i = Math.max(0, place - m + 1); i <= Math.min(place, str1.length() - 1); i++)
            if (str1.charAt(i) == 'T') letters.add(str2.charAt(place - i));
        for (char c : letters) {
            word.append(c);
            if (extend(word, str1, str2)) return true;
            word.setLength(place);
        }
        return false;
    }
}
