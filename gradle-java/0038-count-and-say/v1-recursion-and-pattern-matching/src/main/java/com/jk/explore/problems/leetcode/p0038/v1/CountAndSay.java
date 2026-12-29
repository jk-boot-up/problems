package com.jk.explore.problems.leetcode.p0038.v1;

import java.util.*;

public class CountAndSay {

    public String countAndSay(int n) {
        if (n == 1) return "1";
        return java.util.regex.Pattern.compile("(.)\\1*").matcher(countAndSay(n - 1))
                .replaceAll(run -> run.group().length() + run.group(1));
    }
}
