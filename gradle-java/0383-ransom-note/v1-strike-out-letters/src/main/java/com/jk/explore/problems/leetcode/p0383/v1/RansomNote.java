package com.jk.explore.problems.leetcode.p0383.v1;

import java.util.*;

public class RansomNote {

    public boolean canConstruct(String ransomNote, String magazine) {
        StringBuilder letters = new StringBuilder(magazine);
        for (char c : ransomNote.toCharArray()) {
            int i = letters.indexOf(String.valueOf(c));
            if (i < 0) return false;
            letters.deleteCharAt(i);
        }
        return true;
    }
}
