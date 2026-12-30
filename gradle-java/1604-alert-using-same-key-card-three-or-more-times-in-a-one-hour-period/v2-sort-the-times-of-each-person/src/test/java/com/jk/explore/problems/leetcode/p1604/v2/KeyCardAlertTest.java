package com.jk.explore.problems.leetcode.p1604.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class KeyCardAlertTest {

    private final KeyCardAlert solution = new KeyCardAlert();

    @Test
    void examples() {
        assertEquals(List.of("daniel"), solution.alertNames(new String[]{"daniel","daniel","daniel","luis","luis","luis","luis"}, new String[]{"10:00","10:40","11:00","09:00","11:00","13:00","15:00"}));
        assertEquals(List.of("bob"), solution.alertNames(new String[]{"alice","alice","alice","bob","bob","bob","bob"}, new String[]{"12:01","12:00","18:00","21:00","21:20","21:30","23:00"}));
        assertEquals(List.of(), solution.alertNames(new String[]{"john","john","john"}, new String[]{"23:58","23:59","00:01"}));
        assertEquals(List.of("a","b"), solution.alertNames(new String[]{"b","b","b","a","a","a"}, new String[]{"01:00","01:10","01:20","05:00","05:01","06:00"}));
    }
}
