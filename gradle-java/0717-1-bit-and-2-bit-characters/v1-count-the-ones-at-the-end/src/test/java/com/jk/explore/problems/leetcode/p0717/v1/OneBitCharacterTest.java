package com.jk.explore.problems.leetcode.p0717.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class OneBitCharacterTest {

    private final OneBitCharacter solution = new OneBitCharacter();

    @Test
    void examples() {
        assertTrue(solution.isOneBitCharacter(new int[]{1, 0, 0}));
        assertFalse(solution.isOneBitCharacter(new int[]{1, 1, 1, 0}));
        assertTrue(solution.isOneBitCharacter(new int[]{0}));
        assertFalse(solution.isOneBitCharacter(new int[]{0, 1, 0}));
    }
}
