package com.jk.explore.problems.leetcode.p2193.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class PalindromeMovesTest {

    private final PalindromeMoves solution = new PalindromeMoves();

    @Test
    void examples() {
        assertEquals(2, solution.minMovesToMakePalindrome("aabb"));
        assertEquals(2, solution.minMovesToMakePalindrome("letelt"));
        assertEquals(0, solution.minMovesToMakePalindrome("a"));
        assertEquals(4, solution.minMovesToMakePalindrome("caabb"));
        assertEquals(1, solution.minMovesToMakePalindrome("aab"));
    }
}
