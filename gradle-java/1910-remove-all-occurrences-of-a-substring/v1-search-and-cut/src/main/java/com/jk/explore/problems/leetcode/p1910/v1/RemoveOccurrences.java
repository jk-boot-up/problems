package com.jk.explore.problems.leetcode.p1910.v1;

import java.util.*;

public class RemoveOccurrences {

    public String removeOccurrences(String s, String part) {
        StringBuilder text = new StringBuilder(s);
        for (int i = text.indexOf(part); i >= 0; i = text.indexOf(part)) text.delete(i, i + part.length());
        return text.toString();
    }
}
