// Package check for the NPSP catalog zip: list, digests and names, using system classes only.
@IsTest
private class NPSP_TemplateCatalog_Test {
    private static final String PREFIX = 'FTK_TC_NPSP_';
    private static final String BUNDLE = 'FTK_TemplateCatalog_npsp';

    /** The package's one catalog zip: its list is catalogs/npsp.json and each recipe is recipes/ + resource + .json. */
    private static Compression.ZipReader loadZip() {
        List<StaticResource> found = [SELECT Name, Body FROM StaticResource WHERE Name = :BUNDLE WITH USER_MODE];
        System.assertEquals(1, found.size(), 'The NPSP catalog zip must exist exactly once');
        return new Compression.ZipReader(found[0].Body);
    }
    private static Map<String,Object> loadIndex(Compression.ZipReader reader) {
        return (Map<String,Object>) JSON.deserializeUntyped(reader.extract('catalogs/npsp.json').toString());
    }

    private static User lowUser() {
        Profile p = [SELECT Id FROM Profile WHERE Name = 'Minimum Access - Salesforce' LIMIT 1];
        return new User(Alias = 'tcat', Email = 'tcat@example.com', Username = 'tcat' + System.currentTimeMillis() + '@example.com', LastName = 'Catalog', ProfileId = p.Id, TimeZoneSidKey = 'America/New_York', LocaleSidKey = 'en_US', EmailEncodingKey = 'UTF-8', LanguageLocaleKey = 'en_US');
    }

    @IsTest
    static void indexListsAllTemplatesWithMatchingDigests() {
        System.runAs(lowUser()) {
            checkIndex();
        }
    }

    private static void checkIndex() {
        Compression.ZipReader reader = loadZip();
        Map<String,Object> index = loadIndex(reader);
        System.assertEquals('npsp', (String) index.get('catalogId'), 'catalogId equals its file name in the zip');
        System.assertEquals(2, (Integer) index.get('schemaVersion'), 'Extension catalogs use schema 2');
        List<Object> templates = (List<Object>) index.get('templates');
        System.assertEquals(36, templates.size(), 'Thirty-six templates');
        Set<String> ids = new Set<String>();
        for (Object o : templates) {
            Map<String,Object> t = (Map<String,Object>) o;
            ids.add((String) t.get('id'));
        }
        System.assertEquals(36, ids.size(), 'Template ids are unique');
        for (Object o : templates) {
            Map<String,Object> t = (Map<String,Object>) o;
            String name = (String) t.get('resource');
            System.assert(!t.containsKey('bundle'), name + ' names no zip of its own: its recipe is in the catalog zip');
            Blob body;
            try { body = reader.extract('recipes/' + name + '.json'); } catch (Exception ex) { body = null; }
            System.assertNotEquals(null, body, 'Missing recipe ' + name + '.json in ' + BUNDLE);
            String digest = EncodingUtil.convertToHex(Crypto.generateDigest('SHA-256', body));
            System.assertEquals((String) t.get('digest'), digest, 'Digest mismatch for ' + name);
        }
    }

    @IsTest
    static void everyResourceNameFollowsTheNamingRule() {
        System.runAs(lowUser()) {
            checkNames();
        }
    }

    private static void checkNames() {
        Pattern valid = Pattern.compile('[A-Za-z][A-Za-z0-9_]{0,39}');
        for (Object o : (List<Object>) loadIndex(loadZip()).get('templates')) {
            String name = (String) ((Map<String,Object>) o).get('resource');
            System.assert(name.startsWith(PREFIX), name + ' must start with ' + PREFIX);
            System.assert(valid.matcher(name).matches(), name + ' must be at most 40 letters, digits or underscores');
        }
    }
}
