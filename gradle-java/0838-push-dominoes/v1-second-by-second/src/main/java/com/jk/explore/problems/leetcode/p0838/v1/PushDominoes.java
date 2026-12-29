package com.jk.explore.problems.leetcode.p0838.v1;

import java.util.*;

public class PushDominoes {

    public String pushDominoes(String dominoes) {
        char[] now = dominoes.toCharArray();
        for (boolean changed = true; changed; ) {
            changed = false;
            char[] next = now.clone();
            for (int i = 0; i < now.length; i++) {
                if (now[i] != '.') continue;
                boolean fromLeft = i > 0 && now[i - 1] == 'R', fromRight = i + 1 < now.length && now[i + 1] == 'L';
                if (fromLeft == fromRight) continue;
                next[i] = fromLeft ? 'R' : 'L';
                changed = true;
            }
            now = next;
        }
        return new String(now);
    }
}
