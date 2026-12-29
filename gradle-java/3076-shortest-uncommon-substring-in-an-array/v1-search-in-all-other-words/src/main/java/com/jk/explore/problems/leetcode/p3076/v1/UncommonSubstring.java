package com.jk.explore.problems.leetcode.p3076.v1;

import java.util.*;

public class UncommonSubstring {

    public String[] shortestSubstrings(String[] arr) {
        String[] out = new String[arr.length];
        for (int w = 0; w < arr.length; w++) {
            out[w] = "";
            for (int length = 1; length <= arr[w].length() && out[w].isEmpty(); length++) {
                for (int i = 0; i + length <= arr[w].length(); i++) {
                    String part = arr[w].substring(i, i + length);
                    boolean better = out[w].isEmpty() || part.compareTo(out[w]) < 0;
                    if (better && isUncommon(arr, w, part)) out[w] = part;
                }
            }
        }
        return out;
    }

    private boolean isUncommon(String[] arr, int own, String part) {
        for (int i = 0; i < arr.length; i++) if (i != own && arr[i].contains(part)) return false;
        return true;
    }
}
