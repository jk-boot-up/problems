package com.jk.explore.problems.leetcode.p2751.v1;

import java.util.ArrayList;
import java.util.Collections;
import java.util.Comparator;
import java.util.List;

public class RobotCollisions {

    public List<Integer> survivedRobotsHealths(int[] positions, int[] healths, String directions) {
        List<Integer> line = new ArrayList<>();
        for (int i = 0; i < positions.length; i++) line.add(i);
        line.sort(Comparator.comparingInt(i -> positions[i]));
        int[] health = healths.clone();
        for (int k = 0; k + 1 < line.size(); ) {
            int a = line.get(k), b = line.get(k + 1);
            if (directions.charAt(a) != 'R' || directions.charAt(b) != 'L') {
                k++;
                continue;
            }
            if (health[a] == health[b]) {
                line.remove(k + 1);
                line.remove(k);
            } else {
                int winner = health[a] > health[b] ? a : b;
                health[winner]--;
                line.remove(winner == a ? k + 1 : k);
            }
            k = 0;
        }
        Collections.sort(line);
        List<Integer> out = new ArrayList<>();
        for (int i : line) out.add(health[i]);
        return out;
    }
}
