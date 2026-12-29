package com.jk.explore.problems.leetcode.p0792.v1;

import java.util.*;

public class MatchingSubsequences {

    public int numMatchingSubseq(String s, String[] words) {
        int done = 0;
        for (String word : words) {
            int at = 0;
            for (int i = 0; i < s.length() && at < word.length(); i++) if (s.charAt(i) == word.charAt(at)) at++;
            if (at == word.length()) done++;
        }
        return done;
    }
}
