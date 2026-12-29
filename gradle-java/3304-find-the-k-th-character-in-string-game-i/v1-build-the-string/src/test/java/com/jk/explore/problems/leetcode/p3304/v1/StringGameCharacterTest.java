package com.jk.explore.problems.leetcode.p3304.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class StringGameCharacterTest {

    private final StringGameCharacter solution = new StringGameCharacter();

    @Test
    void examples() {
        assertEquals('b', solution.kthCharacter(5));
        assertEquals('c', solution.kthCharacter(10));
        assertEquals('a', solution.kthCharacter(1));
        assertEquals('i', solution.kthCharacter(256));
    }
}
