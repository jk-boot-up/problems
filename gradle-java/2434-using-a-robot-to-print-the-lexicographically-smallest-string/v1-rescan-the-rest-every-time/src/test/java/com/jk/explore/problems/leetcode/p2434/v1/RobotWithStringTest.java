package com.jk.explore.problems.leetcode.p2434.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class RobotWithStringTest {

    private final RobotWithString solution = new RobotWithString();

    @Test
    void examples() {
        assertEquals("azz", solution.robotWithString("zza"));
        assertEquals("abc", solution.robotWithString("bac"));
        assertEquals("addb", solution.robotWithString("bdda"));
        assertEquals("a", solution.robotWithString("a"));
    }
}
