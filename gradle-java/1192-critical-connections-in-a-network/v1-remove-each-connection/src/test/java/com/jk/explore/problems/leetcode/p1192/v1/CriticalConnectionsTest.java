package com.jk.explore.problems.leetcode.p1192.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class CriticalConnectionsTest {

    private final CriticalConnections solution = new CriticalConnections();

    private void check(String expected, int n, int[][] edges) {
        List<List<Integer>> in = new ArrayList<>();
        for (int[] e : edges) in.add(List.of(e[0], e[1]));
        List<String> got = new ArrayList<>();
        for (List<Integer> e : solution.criticalConnections(n, in)) got.add(Math.min(e.get(0), e.get(1)) + "-" + Math.max(e.get(0), e.get(1)));
        Collections.sort(got);
        assertEquals(expected, String.join(" ", got));
    }

    @Test
    void examples() {
        check("1-3", 4, new int[][]{{0, 1}, {1, 2}, {2, 0}, {1, 3}});
        check("0-1", 2, new int[][]{{0, 1}});
        check("", 3, new int[][]{{0, 1}, {1, 2}, {2, 0}});
        check("2-3", 6, new int[][]{{0, 1}, {1, 2}, {2, 0}, {2, 3}, {3, 4}, {4, 5}, {5, 3}});
    }
}
