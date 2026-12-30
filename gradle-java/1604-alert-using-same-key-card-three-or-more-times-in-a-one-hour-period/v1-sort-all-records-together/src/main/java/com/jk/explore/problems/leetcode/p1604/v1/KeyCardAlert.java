package com.jk.explore.problems.leetcode.p1604.v1;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.Comparator;
import java.util.List;

public class KeyCardAlert {

    public List<String> alertNames(String[] keyName, String[] keyTime) {
        String[][] uses = new String[keyName.length][];
        for (int i = 0; i < uses.length; i++) uses[i] = new String[]{keyName[i], keyTime[i]};
        Arrays.sort(uses, Comparator.comparing((String[] u) -> u[0]).thenComparing(u -> u[1]));
        List<String> out = new ArrayList<>();
        for (int i = 2; i < uses.length; i++) {
            String name = uses[i][0];
            if (!name.equals(uses[i - 2][0]) || !out.isEmpty() && out.getLast().equals(name)) continue;
            if (minute(uses[i][1]) - minute(uses[i - 2][1]) <= 60) out.add(name);
        }
        return out;
    }

    private int minute(String t) {
        return 60 * Integer.parseInt(t.substring(0, 2)) + Integer.parseInt(t.substring(3));
    }
}
