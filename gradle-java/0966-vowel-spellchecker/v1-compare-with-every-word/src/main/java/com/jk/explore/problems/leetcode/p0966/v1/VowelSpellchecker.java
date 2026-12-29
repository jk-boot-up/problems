package com.jk.explore.problems.leetcode.p0966.v1;

import java.util.*;

public class VowelSpellchecker {

    public String[] spellchecker(String[] wordlist, String[] queries) {
        String[] out = new String[queries.length];
        for (int i = 0; i < out.length; i++) {
            String q = queries[i], lower = null, masked = null, exact = null;
            for (String w : wordlist) {
                if (w.equals(q)) exact = w;
                if (lower == null && w.equalsIgnoreCase(q)) lower = w;
                if (masked == null && similar(w, q)) masked = w;
            }
            out[i] = exact != null ? exact : lower != null ? lower : masked != null ? masked : "";
        }
        return out;
    }

    private boolean similar(String a, String b) {
        if (a.length() != b.length()) return false;
        for (int i = 0; i < a.length(); i++) {
            char x = Character.toLowerCase(a.charAt(i)), y = Character.toLowerCase(b.charAt(i));
            if (x != y && ("aeiou".indexOf(x) < 0 || "aeiou".indexOf(y) < 0)) return false;
        }
        return true;
    }
}
