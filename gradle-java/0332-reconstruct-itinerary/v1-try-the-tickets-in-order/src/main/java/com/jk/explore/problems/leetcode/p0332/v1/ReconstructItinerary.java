package com.jk.explore.problems.leetcode.p0332.v1;

import java.util.ArrayList;
import java.util.Comparator;
import java.util.List;

public class ReconstructItinerary {

    public List<String> findItinerary(List<List<String>> tickets) {
        List<List<String>> sorted = new ArrayList<>(tickets);
        sorted.sort(Comparator.comparing(t -> t.get(1)));
        List<String> way = new ArrayList<>(List.of("JFK"));
        travel(sorted, new boolean[sorted.size()], way);
        return way;
    }

    private boolean travel(List<List<String>> tickets, boolean[] used, List<String> way) {
        if (way.size() == tickets.size() + 1) return true;
        String here = way.getLast();
        for (int i = 0; i < used.length; i++) {
            if (used[i] || !tickets.get(i).get(0).equals(here)) continue;
            used[i] = true;
            way.add(tickets.get(i).get(1));
            if (travel(tickets, used, way)) return true;
            way.removeLast();
            used[i] = false;
        }
        return false;
    }
}
