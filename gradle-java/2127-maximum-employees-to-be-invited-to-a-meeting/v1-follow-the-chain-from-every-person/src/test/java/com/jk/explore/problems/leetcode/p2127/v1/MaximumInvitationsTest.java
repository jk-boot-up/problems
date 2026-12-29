package com.jk.explore.problems.leetcode.p2127.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MaximumInvitationsTest {

    private final MaximumInvitations solution = new MaximumInvitations();

    @Test
    void examples() {
        assertEquals(3, solution.maximumInvitations(new int[]{2, 2, 1, 2}));
        assertEquals(3, solution.maximumInvitations(new int[]{1, 2, 0}));
        assertEquals(4, solution.maximumInvitations(new int[]{3, 0, 1, 4, 1}));
        assertEquals(6, solution.maximumInvitations(new int[]{1, 0, 0, 2, 1, 4, 7, 8, 9, 6, 7, 10, 8}));
        assertEquals(4, solution.maximumInvitations(new int[]{1, 0, 3, 2}));
    }
}
