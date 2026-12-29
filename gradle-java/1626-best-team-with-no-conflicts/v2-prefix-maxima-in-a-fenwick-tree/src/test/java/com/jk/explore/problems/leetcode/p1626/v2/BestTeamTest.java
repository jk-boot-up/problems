package com.jk.explore.problems.leetcode.p1626.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class BestTeamTest {

    private final BestTeam solution = new BestTeam();

    @Test
    void examples() {
        assertEquals(34, solution.bestTeamScore(new int[]{1, 3, 5, 10, 15}, new int[]{1, 2, 3, 4, 5}));
        assertEquals(16, solution.bestTeamScore(new int[]{4, 5, 6, 5}, new int[]{2, 1, 2, 1}));
        assertEquals(6, solution.bestTeamScore(new int[]{1, 2, 3, 5}, new int[]{8, 9, 10, 1}));
        assertEquals(20, solution.bestTeamScore(new int[]{5, 5, 5, 5}, new int[]{3, 1, 2, 1}));
    }
}
