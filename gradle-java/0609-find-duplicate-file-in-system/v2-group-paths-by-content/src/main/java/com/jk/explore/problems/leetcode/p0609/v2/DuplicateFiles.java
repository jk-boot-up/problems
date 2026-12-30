package com.jk.explore.problems.leetcode.p0609.v2;

import java.util.ArrayList;
import java.util.List;

public class DuplicateFiles {

    public List<List<String>> findDuplicate(String[] paths) {
        MyHashMap<String, List<String>> byContent = new MyHashMap<>();
        for (String line : paths) {
            String[] parts = line.split(" ");
            for (int i = 1; i < parts.length; i++) {
                int open = parts[i].indexOf('(');
                String content = parts[i].substring(open + 1, parts[i].length() - 1);
                byContent.computeIfAbsent(content, k -> new ArrayList<>()).add(parts[0] + "/" + parts[i].substring(0, open));
            }
        }
        List<List<String>> groups = new ArrayList<>();
        for (List<String> files : byContent.values()) if (files.size() > 1) groups.add(files);
        return groups;
    }
}
