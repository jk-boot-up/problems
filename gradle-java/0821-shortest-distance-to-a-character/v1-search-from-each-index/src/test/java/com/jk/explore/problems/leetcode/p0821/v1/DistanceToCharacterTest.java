package com.jk.explore.problems.leetcode.p0821.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class DistanceToCharacterTest {

    private final DistanceToCharacter solution = new DistanceToCharacter();

    @Test
    void examples() {
        assertArrayEquals(new int[]{3, 2, 1, 0, 1, 0, 0, 1, 2, 2, 1, 0}, solution.shortestToChar("loveleetcode", 'e'));
        assertArrayEquals(new int[]{3, 2, 1, 0}, solution.shortestToChar("aaab", 'b'));
        assertArrayEquals(new int[]{0, 1, 2}, solution.shortestToChar("bca", 'b'));
    }
}
