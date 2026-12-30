package com.jk.explore.problems.leetcode.p1948.v1;

import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import java.util.TreeMap;

public class DuplicateFolders {

    private static class Folder {
        final TreeMap<String, Folder> children = new TreeMap<>();
        String text = "";
    }

    private final MyHashMap<String, Integer> count = new MyHashMap<>();

    public List<List<String>> deleteDuplicateFolder(List<List<String>> paths) {
        Folder root = new Folder();
        for (List<String> path : paths) {
            Folder folder = root;
            for (String name : path) folder = folder.children.computeIfAbsent(name, k -> new Folder());
        }
        write(root);
        List<List<String>> kept = new ArrayList<>();
        collect(root, new ArrayList<>(), kept);
        return kept;
    }

    private void write(Folder folder) {
        if (folder.children.isEmpty()) return;
        StringBuilder text = new StringBuilder();
        for (Map.Entry<String, Folder> child : folder.children.entrySet()) {
            write(child.getValue());
            text.append(child.getKey()).append('(').append(child.getValue().text).append(')');
        }
        folder.text = text.toString();
        count.merge(folder.text, 1, Integer::sum);
    }

    private void collect(Folder folder, List<String> path, List<List<String>> kept) {
        for (Map.Entry<String, Folder> child : folder.children.entrySet()) {
            if (count.getOrDefault(child.getValue().text, 0) > 1) continue;
            path.add(child.getKey());
            kept.add(new ArrayList<>(path));
            collect(child.getValue(), path, kept);
            path.removeLast();
        }
    }
}
