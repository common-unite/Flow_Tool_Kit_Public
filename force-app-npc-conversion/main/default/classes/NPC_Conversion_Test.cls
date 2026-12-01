/**End-to-end tests for the NPC PersonAccount conversion (#74): one family per test, the whole platform-event chain walked with Test.getEventBus().deliver(). Two template shapes cover both controller orders: people first (Household mode with Contact1 Add to Account) and Account first.**/
@IsTest
private class NPC_Conversion_Test {

    /**People first: the NPC controller runs Contact 1 ahead of the Account rule when Household mode, a PersonAccount record type and Contact1 Add to Account meet.**/
    private static final String HOUSEHOLD_RULES = 'Account;Account is Household;Contact1;Contact1 👉 Add to Account;Contact2;Contact2 👉 Add to Account;Create Relationships;Contact1 👉 Is Primary Group;Contact1 👉 Included In Group;Contact2 👉 Is Primary Group;Contact2 👉 Included In Group';
    /**Account first: without Contact1 Add to Account the packaged order stands, so the Household exists before any person converts.**/
    private static final String HOUSEHOLD_RULES_PLAIN = 'Account;Account is Household;Contact1;Contact1 👉 Add to Account;Contact2;Contact2 👉 Add to Account;Create Relationships';

    /**Every template names an Account record type, as a configured template in the wild does. It also
       dodges a packaging build-org platform gack: business Account inserts relying on DEFAULT record type
       resolution die there with an internal Salesforce error (IDs 1812735920-*, 1053856087-1582681), while
       the same insert with an explicit RecordTypeId succeeds. In orgs without an Organization record type
       the engine degrades to the default by design, so this stays harmless everywhere else.**/
    private static final String TEST_USERNAME = 'npcconversion@example.com.flowtoolkit.testing';

    @TestSetup
    static void setup() {
        User testUser = new User(FirstName = 'Npc', LastName = 'Conversion', Email = 'npcconversion@example.com', Username = TEST_USERNAME, Alias = 'npcconv',
                ProfileId = [SELECT Id FROM Profile WHERE UserType = 'Standard' AND UserLicense.LicenseDefinitionKey = 'SFDC' AND PermissionsViewSetup = false AND PermissionsApiEnabled = false ORDER BY CreatedDate LIMIT 1].Id,
                TimeZoneSidKey = 'America/Los_Angeles', LocaleSidKey = 'en_US', EmailEncodingKey = 'UTF-8', LanguageLocaleKey = 'en_US');
        insert testUser;
        insert new PermissionSetAssignment(AssigneeId = testUser.Id, PermissionSetId = [SELECT Id FROM PermissionSet WHERE Name = 'Form_Builder_Admin' AND NamespacePrefix = 'FlowToolKit' LIMIT 1].Id);
        System.runAs(testUser) {
            setupData();
        }
    }

    /**A Minimum Access user holding only the Form Builder Admin permission set, the way the package build runs the tests**/
    private static User testUser() {
        return [SELECT Id FROM User WHERE Username = :TEST_USERNAME LIMIT 1];
    }

    private static void setupData() {
        PartyRoleRelation spouse = new PartyRoleRelation(Name = 'Spouse-Spouse-CCR', RoleName = 'Spouse', RelatedRoleName = 'Spouse', RelationshipObjectName = 'Contact_Contact_Relationship', ShouldCreaInversRoleAuto = false);
        PartyRoleRelation parent = new PartyRoleRelation(Name = 'Parent-Child-CCR', RoleName = 'Parent', RelatedRoleName = 'Child', RelationshipObjectName = 'Contact_Contact_Relationship', ShouldCreaInversRoleAuto = false);
        PartyRoleRelation child = new PartyRoleRelation(Name = 'Child-Parent-CCR', RoleName = 'Child', RelatedRoleName = 'Parent', RelationshipObjectName = 'Contact_Contact_Relationship', ShouldCreaInversRoleAuto = false);
        insert new List<PartyRoleRelation>{spouse, parent, child};
        parent.RelatedInverseRecordId = child.Id;
        child.RelatedInverseRecordId = parent.Id;
        update new List<PartyRoleRelation>{parent, child};

        Form_Template__c template = new Form_Template__c(Name = 'NPC Household Intake', Conversion_Type__c = 'Contact(s)', Contact_Record_Type__c = 'PersonAccount', Account_Record_Type__c = 'Organization', Conversion_Rules__c = HOUSEHOLD_RULES, IsActive__c = true);
        Form_Template__c plain = new Form_Template__c(Name = 'NPC Household Intake Plain', Conversion_Type__c = 'Contact(s)', Contact_Record_Type__c = 'PersonAccount', Account_Record_Type__c = 'Organization', Conversion_Rules__c = HOUSEHOLD_RULES_PLAIN, IsActive__c = true);
        Form_Template__c accountOnly = new Form_Template__c(Name = 'NPC Household Only', Conversion_Type__c = 'Contact(s)', Account_Record_Type__c = 'Organization', Conversion_Rules__c = 'Account;Account is Household', IsActive__c = true);
        insert new List<Form_Template__c>{template, plain, accountOnly};
        Form_Template_Page__c page = new Form_Template_Page__c(Form_Template__c = template.Id, Page_Label__c = 'Family', Position__c = 1, Visibility__c = 'Both');
        Form_Template_Page__c plainPage = new Form_Template_Page__c(Form_Template__c = plain.Id, Page_Label__c = 'Family', Position__c = 1, Visibility__c = 'Both');
        insert new List<Form_Template_Page__c>{page, plainPage};
        insert new List<Form_Template_Page_Section__c>{
            new Form_Template_Page_Section__c(Form_Template_Page__c = page.Id, Component_Type__c = 'Repeater', Conversion_Rule__c = 'Contact2', Add_to_Account__c = true),
            new Form_Template_Page_Section__c(Form_Template_Page__c = plainPage.Id, Component_Type__c = 'Repeater', Conversion_Rule__c = 'Contact2', Add_to_Account__c = true)};
    }

    // ---- scenarios ----

    @IsTest
    static void household_headPlusWifeSonDaughter_createsHouseholdMembershipsAndRelationships() {
        System.runAs(testUser()) {
            Id parentId = submitFamily('Haddad', 'omar', new List<Relative>{
                new Relative('Layla', 'Haddad', 'layla', 'Spouse or Partner'),
                new Relative('Sami', 'Haddad', 'sami', 'Child'),
                new Relative('Nour', 'Haddad', 'nour', 'Child')});

            Test.startTest();
            runConversion();
            Test.stopTest();

            Form_Submission__c parent = reload(parentId);
            assertStatusWithLogs('Complete', parent.Conversion_Status__c, parent.Id, 'The main submission must finish');
            System.assertEquals('Updated', parent.Conversion_Status_Contact_1__c, 'The head converts before the Household exists, is queued, and the pass that adds the membership is an update; Updated is the honest final state');
            System.assertEquals('Created', parent.Conversion_Status_Account__c, 'A new Household must be created by the Account rule for a new head');
            System.assert(String.valueOf(parent.Contact_1__c).startsWith('003'), 'Contact 1 must hold the person Contact Id, never the Account Id');

            List<Account> people = [SELECT Id, PersonContactId, LastName FROM Account WHERE IsPersonAccount = true AND PersonEmail LIKE '%haddad.test@example.com'];
            System.assertEquals(4, people.size(), 'Head, wife, son and daughter must each be a Person Account');

            Account household = [SELECT Id, Name FROM Account WHERE IsPersonAccount = false AND Name = 'Haddad Household'];
            System.assertEquals(household.Id, parent.Account__c, 'The submission must point at the Household');
            System.assertEquals(1, [SELECT COUNT() FROM PartyRelationshipGroup WHERE AccountId = :household.Id AND Type = 'Household'], 'The Household needs exactly one Household group');

            List<AccountContactRelation> members = [SELECT ContactId, IsPrimaryMember, IsPrimaryGroup, IsIncludedInGroup, Contact.FirstName FROM AccountContactRelation WHERE AccountId = :household.Id];
            System.assertEquals(4, members.size(), 'All four people must be members of the Household');
            Integer heads = 0;
            for (AccountContactRelation member : members) {
                if (member.IsPrimaryMember) { heads++; System.assertEquals('Omar', member.Contact.FirstName, 'The head of household is the primary member'); }
                System.assert(member.IsPrimaryGroup, member.Contact.FirstName + ': the template says this Household is the primary group for both slots');
                System.assert(member.IsIncludedInGroup, member.Contact.FirstName + ': the template says both slots are included in the group');
            }
            System.assertEquals(1, heads, 'Exactly one primary member');

            for (Form_Submission__c row : [SELECT Conversion_Status__c, Conversion_Status_Contact_2__c, Contact_2__c FROM Form_Submission__c WHERE Parent_Form_Submission__c = :parentId]) {
                System.assertEquals('Complete', row.Conversion_Status__c, 'Every related row must finish');
                System.assertEquals('Created', row.Conversion_Status_Contact_2__c, 'Every relative must be created as Contact 2');
            }
            System.assert(!hasLogWithStatus(parentId, 'Error'), 'A clean run writes no Error log');
        }

        /**Contact Contact Relations are private to the user the conversion ran as, so they are read outside the test user's runAs**/
        Map<String, Integer> pairs = relationPairs();
        System.assertEquals(6, relationCount(), 'Three relationships, both directions each');
        System.assertEquals(1, pairs.get('Layla>Omar:Spouse'), 'Wife to head: Spouse');
        System.assertEquals(1, pairs.get('Omar>Layla:Spouse'), 'Head to wife: Spouse');
        System.assertEquals(1, pairs.get('Sami>Omar:Child'), 'Son to head: Child');
        System.assertEquals(1, pairs.get('Omar>Sami:Parent'), 'Head to son: Parent');
        System.assertEquals(1, pairs.get('Nour>Omar:Child'), 'Daughter to head: Child');
        System.assertEquals(1, pairs.get('Omar>Nour:Parent'), 'Head to daughter: Parent');
    }

    /**#1306: a guest or embedded form sends repeater rows inside the parent's Additional Data, not as related submissions. The controller's Deserialize step creates the rows mid-run, and the next pass must convert them (the base bug #1271 left them unconverted until a reprocess). Until now every NPC test inserted its rows directly, the logged-in path, so this path had no NPC test.**/
    @IsTest
    static void additionalData_guestRows_convertOnTheFirstPassAndJoinTheHousehold() {
        Id parentId;
        System.runAs(testUser()) {
            Form_Template__c template = [SELECT Id FROM Form_Template__c WHERE Name = 'NPC Household Intake'];
            Form_Template_Page_Section__c section = [SELECT Id FROM Form_Template_Page_Section__c WHERE Form_Template_Page__r.Form_Template__c = :template.Id AND Conversion_Rule__c = 'Contact2' LIMIT 1];
            parentId = submitFamily('Haddad', 'omar', new List<Relative>());
            List<Map<String, Object>> rows = new List<Map<String, Object>>();
            for (Relative relative : new List<Relative>{new Relative('Layla', 'Haddad', 'layla', 'Spouse or Partner'), new Relative('Sami', 'Haddad', 'sami', 'Child')}) {
                rows.add(new Map<String, Object>{
                    'FlowToolKit__UniqueId__c' => 'npc-additional-data-' + relative.emailKey,
                    'FlowToolKit__Internal_Is_Related_Record__c' => true,
                    'FlowToolKit__Internal_SectionId__c' => section.Id,
                    'FlowToolKit__Form_Template__c' => template.Id,
                    'FlowToolKit__Status__c' => 'Submitted',
                    'FlowToolKit__Contact2_First_Name__c' => relative.firstName,
                    'FlowToolKit__Contact2_Last_Name__c' => relative.lastName,
                    'FlowToolKit__Contact2_Email__c' => relative.emailKey + '.haddad.test@example.com',
                    'FlowToolKit__Contact2_Relationship_to_Contact1__c' => relative.relationship});
            }
            update new Form_Submission__c(Id = parentId, Internal_Additional_Data__c = JSON.serialize(rows));

            Test.startTest();
            runConversion();
            Test.stopTest();

            Form_Submission__c parent = reload(parentId);
            assertStatusWithLogs('Complete', parent.Conversion_Status__c, parentId, 'The parent must finish with its guest rows');
            List<Form_Submission__c> created = [SELECT Conversion_Status__c, Conversion_Status_Contact_2__c FROM Form_Submission__c WHERE Parent_Form_Submission__c = :parentId];
            System.assertEquals(2, created.size(), 'Each Additional Data row becomes a related submission');
            for (Form_Submission__c row : created) {
                System.assertEquals('Complete', row.Conversion_Status__c, 'Every guest row must convert on the first pass, with no reprocess');
                System.assertEquals('Created', row.Conversion_Status_Contact_2__c, 'Every guest relative must be created as Contact 2');
            }
            System.assert(!hasLogWithStatus(parentId, 'Error'), 'A clean run writes no Error log');
        }

        /**Read outside the test user's runAs. The Deserialize step creates the guest rows while the conversion runs from its platform event, so the rows, and the people converted from them, are owned by the Automated Process user, not by the submission's owner: with private Accounts the submitting user cannot see those Person Accounts (#1306 finding). Contact Contact Relations are private the same way.**/
        Id householdId = [SELECT Account__c FROM Form_Submission__c WHERE Id = :parentId].Account__c;
        System.assertEquals(3, [SELECT COUNT() FROM Account WHERE IsPersonAccount = true AND PersonEmail LIKE '%haddad.test@example.com'], 'Head, wife and son must each be a Person Account');
        System.assertEquals(3, [SELECT COUNT() FROM AccountContactRelation WHERE AccountId = :householdId], 'All three people must be members of the Household');
        Map<String, Integer> pairs = relationPairs();
        System.assertEquals(4, relationCount(), 'Two relationships, both directions each');
        System.assertEquals(1, pairs.get('Layla>Omar:Spouse'), 'Wife to head: Spouse');
        System.assertEquals(1, pairs.get('Omar>Sami:Parent'), 'Head to son: Parent');
    }

    /**A returning family, submitted again in full, matches every person, finds its Household through the head and records nothing twice. Since base 5.3 a test gets one conversion phase, so the second pass is a second submission rather than a Reprocess of the first.**/
    @IsTest
    static void returningFamily_sameMembers_createsNothingNew() {
        System.runAs(testUser()) {
            List<Relative> family = new List<Relative>{
                new Relative('Layla', 'Haddad', 'layla', 'Spouse or Partner'),
                new Relative('Sami', 'Haddad', 'sami', 'Child')};
            Id firstId = submitFamily('Haddad', 'omar', family);

            Test.startTest();
            runConversion();
            Id secondId = submitFamily('Haddad', 'omar', family);
            runConversion();
            Test.stopTest();

            Form_Submission__c first = reload(firstId);
            Form_Submission__c second = reload(secondId);
            assertStatusWithLogs('Complete', second.Conversion_Status__c, second.Id, 'The returning family must finish');
            System.assertEquals('Matched', second.Conversion_Status_Contact_1__c, 'The head is found by email, not created');
            System.assertEquals(first.Contact_1__c, second.Contact_1__c, 'Both submissions point at the same head');
            System.assertEquals(first.Account__c, second.Account__c, 'The Household is found through the head, never created again');
            System.assertEquals(3, [SELECT COUNT() FROM Account WHERE IsPersonAccount = true AND LastName = 'Haddad'], 'Head, wife and son exist once each');
            System.assertEquals(1, [SELECT COUNT() FROM PartyRelationshipGroup], 'One Household group');
            System.assertEquals(3, [SELECT COUNT() FROM AccountContactRelation WHERE AccountId = :first.Account__c], 'One membership each');
        }
        System.assertEquals(4, relationCount(), 'Two relationships, both directions each, recorded once');
    }

    @IsTest
    static void returningHead_aloneWithAccountIsHousehold_joinsExistingHousehold() {
        System.runAs(testUser()) {
            Id firstId = submitFamily('Haddad', 'omar', new List<Relative>{ new Relative('Layla', 'Haddad', 'layla', 'Spouse or Partner') });
            Form_Template__c joinTemplate = new Form_Template__c(Name = 'NPC Household Join', Conversion_Type__c = 'Contact(s)', Contact_Record_Type__c = 'PersonAccount', Account_Record_Type__c = 'Organization', Conversion_Rules__c = 'Account;Account is Household;Contact1;Contact1 👉 Add to Account', IsActive__c = true);
            insert joinTemplate;

            Test.startTest();
            runConversion();
            Form_Submission__c again = newSubmission(joinTemplate.Id, 'Omar', 'Haddad', 'omar.haddad.test@example.com', 'Submitted');
            insert again;
            runConversion();
            Test.stopTest();

            Id householdId = reload(firstId).Account__c;
            Form_Submission__c reloaded = reload(again.Id);
            assertStatusWithLogs('Complete', reloaded.Conversion_Status__c, reloaded.Id, 'returningHead');
            System.assertNotEquals(null, householdId, 'The first family created its Household');
            System.assertEquals('Matched', reloaded.Conversion_Status_Contact_1__c, 'The returning head must match the existing Person Account by email');
            System.assertEquals('Updated', reloaded.Conversion_Status_Account__c, 'The Account rule ran first and recognised the family through the head\'s email, so the existing Household was updated');
            System.assertEquals(householdId, reloaded.Account__c, 'The same Household, found through the head\'s email and membership');
            System.assertEquals(1, [SELECT COUNT() FROM Account WHERE IsPersonAccount = false AND Name = 'Haddad Household'], 'No second Household');
            System.assertEquals(2, [SELECT COUNT() FROM AccountContactRelation WHERE AccountId = :householdId], 'No duplicate membership for the head');
            List<Form_Submission_Conversion_Log__c> assignHouseholdLogs = [SELECT RecordId__c, Log_Message__c FROM Form_Submission_Conversion_Log__c WHERE Form_Submission__c = :reloaded.Id AND Event_Name__c = 'Assign Household'];
            System.assertEquals(1, assignHouseholdLogs.size(), 'Finding the family\'s Household is logged once, as Assign Household (#1312)');
            System.assertEquals(null, assignHouseholdLogs[0].RecordId__c, 'The Assign Household row points at no record, so it never reads as a conversion (#1312)');
            System.assert(assignHouseholdLogs[0].Log_Message__c.contains('Existing Household ' + householdId + ' matched and assigned to the submission'), 'The row names the Household it found (#1312): ' + assignHouseholdLogs[0].Log_Message__c);
            System.assertEquals(1, [SELECT COUNT() FROM Form_Submission_Conversion_Log__c WHERE Form_Submission__c = :reloaded.Id AND Event_Name__c = 'Convert Account'], 'Only the Account rule itself reads as an Account conversion (#1312)');
        }
    }

    // ---- failures ----

    @IsTest
    static void missingRole_errorsTheRelatedRowAndHaltsTheConversion() {
        System.runAs(testUser()) {
            Id parentId = submitFamily('Haddad', 'omar', new List<Relative>{ new Relative('Rami', 'Haddad', 'rami', 'Sibling') });

            Test.startTest();
            runConversion();
            Test.stopTest();

            Form_Submission__c row = [SELECT Conversion_Status__c, Conversion_Status_Contact_2__c, Contact_2__c FROM Form_Submission__c WHERE Parent_Form_Submission__c = :parentId LIMIT 1];
            assertStatusWithLogs('Error', row.Conversion_Status_Contact_2__c, row.Id, 'The slot goes back to Error by design, so Reprocess runs the person and their relationship again');
            System.assertNotEquals(null, row.Contact_2__c, 'The person record itself was still created and stamped');
            System.assertEquals('Error', row.Conversion_Status__c, 'A relationship value with no Party Role Relation errors the row');
            System.assert(hasLogContaining(row.Id, 'Upsert Relationships'), 'The Error log must point at the relationship step (messages are static by design; the missing role is found in Setup)');
            System.assertNotEquals('Complete', reload(parentId).Conversion_Status__c, 'The conversion halts so Reprocess can retry once the role exists');
        }
        System.assertEquals(0, relationCount(), 'No relationship is written without a role');
    }

    @IsTest
    static void blankLastName_errorsThePersonAndWritesNoHousehold() {
        System.runAs(testUser()) {
            Id templateId = [SELECT Id FROM Form_Template__c WHERE Name = 'NPC Household Intake Plain'].Id;
            Form_Submission__c parent = newSubmission(templateId, 'Nameless', '', 'nameless.haddad.test@example.com', 'Submitted');

            Test.startTest();
            insert parent;
            runConversion();
            Test.stopTest();

            Form_Submission__c reloaded = reload(parent.Id);
            System.assertEquals('Error', reloaded.Conversion_Status_Contact_1__c, 'People first: a Person Account needs a last name, and the insert failure lands on Contact 1');
            System.assert(hasLogWithStatus(parent.Id, 'Error'), 'The failure must be logged');
            System.assertEquals(null, reloaded.Account__c, 'No Household is written');
            System.assertNotEquals('Complete', reloaded.Conversion_Status__c, 'The conversion halts so Reprocess can retry once the form carries a name');
            System.assertEquals(0, [SELECT COUNT() FROM Account WHERE Name = ' Household' OR Name = 'Household'], 'No unnamed Household is created');
        }
    }

    @IsTest
    static void blankRelationshipValue_isLoggedAndSkipped_notAnError() {
        System.runAs(testUser()) {
            Id parentId = submitFamily('Haddad', 'omar', new List<Relative>{ new Relative('Layla', 'Haddad', 'layla', null) });

            Test.startTest();
            runConversion();
            Test.stopTest();

            Form_Submission__c row = [SELECT Conversion_Status__c, Conversion_Status_Contact_2__c, Contact_2__c FROM Form_Submission__c WHERE Parent_Form_Submission__c = :parentId LIMIT 1];
            assertStatusWithLogs('Complete', row.Conversion_Status__c, row.Id, 'A blank relationship value is not an error');
            System.assertEquals('Created', row.Conversion_Status_Contact_2__c);
            System.assertEquals(1, [SELECT COUNT() FROM AccountContactRelation WHERE ContactId = :row.Contact_2__c AND AccountId = :reload(parentId).Account__c], 'The relative still joins the Household');
            assertStatusWithLogs('Complete', reload(parentId).Conversion_Status__c, parentId, 'membershipSubRulesOff');
        }
        System.assertEquals(0, relationCount(), 'Nothing to record without a value');
    }

    @IsTest
    static void membershipSubRulesOff_leavesGroupFlagsFalse() {
        System.runAs(testUser()) {
            Id parentId = submitFamily('NPC Household Intake Plain', 'Haddad', 'omar', new List<Relative>{ new Relative('Layla', 'Haddad', 'layla', 'Spouse or Partner') });

            Test.startTest();
            runConversion();
            Test.stopTest();

            assertStatusWithLogs('Complete', reload(parentId).Conversion_Status__c, parentId, 'membershipSubRulesOff');
            for (AccountContactRelation member : [SELECT IsPrimaryGroup, IsIncludedInGroup, IsPrimaryMember, Contact.FirstName FROM AccountContactRelation WHERE Account.Name = 'Haddad Household']) {
                System.assert(!member.IsPrimaryGroup, member.Contact.FirstName + ': without the sub-rule this is not the primary group');
                System.assert(!member.IsIncludedInGroup, member.Contact.FirstName + ': without the sub-rule the person is not included in the group');
            }
            System.assertEquals(1, [SELECT COUNT() FROM AccountContactRelation WHERE Account.Name = 'Haddad Household' AND IsPrimaryMember = true], 'The head is still the primary member regardless of the sub-rules');
        }
    }

    @IsTest
    static void primaryGroup_movingToAnotherHousehold_clearsThePreviousPrimaryGroup() {
        System.runAs(testUser()) {
            insert new PartyRoleRelation(Name = 'Sibling-Sibling-CCR', RoleName = 'Sibling', RelatedRoleName = 'Sibling', RelationshipObjectName = 'Contact_Contact_Relationship', ShouldCreaInversRoleAuto = false);
            Id firstId = submitFamily('Haddad', 'omar', new List<Relative>{ new Relative('Layla', 'Haddad', 'layla', 'Spouse or Partner') });

            Test.startTest();
            runConversion();
            Id secondId = submitFamily('Karam', 'nadia', new List<Relative>{ new Relative('Layla', 'Haddad', 'layla', 'Sibling') });
            runConversion();
            Test.stopTest();

            Id firstHousehold = reload(firstId).Account__c;
            Id secondHousehold = reload(secondId).Account__c;
            System.assertNotEquals(null, firstHousehold, 'Omar creates the Haddad Household');
            System.assertNotEquals(firstHousehold, secondHousehold, 'Nadia creates her own Household');
            assertStatusWithLogs('Complete', reload(secondId).Conversion_Status__c, secondId, 'primaryGroup');
            List<AccountContactRelation> laylas = [SELECT AccountId, IsPrimaryGroup FROM AccountContactRelation WHERE Contact.FirstName = 'Layla' AND IsDirect = false];
            System.assertEquals(2, laylas.size(), 'Layla is a member of both Households');
            for (AccountContactRelation membership : laylas) {
                System.assertEquals(membership.AccountId == secondHousehold, membership.IsPrimaryGroup, 'Only the newest Household is Layla\'s primary group; the previous one was cleared');
            }
        }
    }

    /**The Primary Contact flag on a relative's row: that person takes the household's primary seat and the head is demoted, and a later unflagged pass for the head never takes it back.**/
    @IsTest
    static void primaryContactFlag_onRelativeRow_makesThatPersonPrimaryAndKeepsIt() {
        System.runAs(testUser()) {
            Id parentId = submitFamily('Haddad', 'omar', new List<Relative>{
                new Relative('Layla', 'Haddad', 'layla', 'Spouse or Partner', true),
                new Relative('Sami', 'Haddad', 'sami', 'Child')});

            Test.startTest();
            runConversion();
            Id laterId = submitFamily('Haddad', 'omar', new List<Relative>());
            runConversion();
            Test.stopTest();

            Id household = reload(parentId).Account__c;
            assertStatusWithLogs('Complete', reload(laterId).Conversion_Status__c, laterId, 'later unflagged pass');
            System.assertEquals(household, reload(laterId).Account__c, 'The later pass finds the same Household through the head');
            List<AccountContactRelation> primaries = [SELECT Contact.FirstName FROM AccountContactRelation WHERE AccountId = :household AND IsPrimaryMember = true];
            System.assertEquals(1, primaries.size(), 'Exactly one primary member');
            System.assertEquals('Layla', primaries[0].Contact.FirstName, 'The flagged relative holds the primary seat; the head who created the Household was demoted, and his later unflagged pass does not take it back');
            System.assertEquals(3, [SELECT COUNT() FROM AccountContactRelation WHERE AccountId = :household], 'Head, wife and son are members');
            System.assert(!hasLogWithStatus(parentId, 'Error'), 'A clean run writes no Error log');
        }
    }

    @IsTest
    static void accountOnly_householdWithoutPeople_createsAccountAndGroup() {
        System.runAs(testUser()) {
            Id templateId = [SELECT Id FROM Form_Template__c WHERE Name = 'NPC Household Only'].Id;
            Form_Submission__c parent = newSubmission(templateId, 'Solo', 'Solo', 'solo.solo.test@example.com', 'Submitted');

            Test.startTest();
            insert parent;
            runConversion();
            Test.stopTest();

            Form_Submission__c reloaded = reload(parent.Id);
            assertStatusWithLogs('Complete', reloaded.Conversion_Status__c, reloaded.Id, 'accountOnly');
            System.assertEquals('Created', reloaded.Conversion_Status_Account__c, 'The Account rule alone creates the Household');
            Account household = [SELECT Id, Name, IsPersonAccount FROM Account WHERE Id = :reloaded.Account__c];
            System.assertEquals('Solo Household', household.Name, 'Named after Contact 1 when the form has no Company');
            System.assert(!household.IsPersonAccount, 'A Household is a business account');
            System.assertEquals(1, [SELECT COUNT() FROM PartyRelationshipGroup WHERE AccountId = :household.Id AND Type = 'Household'], 'With its Household group');
            System.assertEquals(0, [SELECT COUNT() FROM AccountContactRelation WHERE AccountId = :household.Id], 'Nobody converted, so nobody is a member yet');
            System.assert(!hasLogWithStatus(parent.Id, 'Error'), 'A clean run writes no Error log');
        }
    }

    // ---- helpers ----

    private class Relative {
        String firstName; String lastName; String emailKey; String relationship; Boolean primary = false;
        Relative(String firstName, String lastName, String emailKey, String relationship) {
            this.firstName = firstName; this.lastName = lastName; this.emailKey = emailKey; this.relationship = relationship;
        }
        Relative(String firstName, String lastName, String emailKey, String relationship, Boolean primary) {
            this(firstName, lastName, emailKey, relationship);
            this.primary = primary;
        }
    }

    /**Head on the main submission, relatives as related rows of the Contact 2 repeater section; returns the parent Id, still to be converted.**/
    private static Id submitFamily(String lastName, String headKey, List<Relative> relatives) {
        return submitFamily('NPC Household Intake', lastName, headKey, relatives);
    }

    private static Id submitFamily(String templateName, String lastName, String headKey, List<Relative> relatives) {
        Form_Template__c template = [SELECT Id FROM Form_Template__c WHERE Name = :templateName];
        Form_Template_Page_Section__c section = [SELECT Id FROM Form_Template_Page_Section__c WHERE Form_Template_Page__r.Form_Template__c = :template.Id AND Conversion_Rule__c = 'Contact2' LIMIT 1];
        Form_Submission__c parent = newSubmission(template.Id, 'Omar', lastName, headKey + '.' + lastName.toLowerCase() + '.test@example.com', 'Draft');
        insert parent;
        List<Form_Submission__c> rows = new List<Form_Submission__c>();
        for (Relative relative : relatives) {
            rows.add(new Form_Submission__c(Form_Template__c = template.Id, Parent_Form_Submission__c = parent.Id, Internal_Is_Related_Record__c = true, Internal_SectionId__c = section.Id,
                Status__c = 'Submitted', Submission_Date__c = System.now(),
                Contact2_First_Name__c = relative.firstName, Contact2_Last_Name__c = relative.lastName,
                Contact2_Email__c = relative.emailKey + '.' + relative.lastName.toLowerCase() + '.test@example.com', Contact2_Relationship_to_Contact1__c = relative.relationship,
                Contact2_Primary_Contact__c = relative.primary));
        }
        insert rows;
        parent.Status__c = 'Submitted';
        update parent; /**Submitted with a submission date and no parent: the packaged record-triggered flow publishes Start**/
        return parent.Id;
    }

    private static Form_Submission__c newSubmission(Id templateId, String firstName, String lastName, String email, String status) {
        return new Form_Submission__c(Form_Template__c = templateId, Status__c = status, Submission_Date__c = System.now(),
            Contact1_First_Name__c = firstName, Contact1_Last_Name__c = lastName, Contact1_Email__c = email);
    }

    /**Walks the event chain: each hop publishes the next event, which the next delivery runs. Forty is far above the longest chain here.**/
    /**Build-org diagnosis: a status assertion that fails inside a packaging build org is unreachable
       afterwards, so on mismatch the whole Conversion Log rides out in the assertion message.**/
    private static void assertStatusWithLogs(String expected, String actual, Id submissionId, String message) {
        if (expected == actual) return;
        List<String> lines = new List<String>();
        for (Form_Submission_Conversion_Log__c log : [SELECT Status__c, Log_Message__c FROM Form_Submission_Conversion_Log__c WHERE Form_Submission__c = :submissionId OR Parent_Form_Submission__c = :submissionId ORDER BY CreatedDate]) {
            lines.add(log.Status__c + ': ' + String.valueOf(log.Log_Message__c).replace('\n', ' ^ '));
        }
        System.assert(false, message + ' | expected ' + expected + ' got ' + actual + ' | LOGS >> ' + String.join(lines, ' /// '));
    }

    private static void runConversion() {
        for (Integer hop = 0; hop < 40; hop++) Test.getEventBus().deliver();
    }

    private static Form_Submission__c reload(Id submissionId) {
        return [SELECT Id, Form_Template__c, Conversion_Status__c, Conversion_Status_Contact_1__c, Conversion_Status_Contact_2__c, Conversion_Status_Account__c, Contact_1__c, Contact_2__c, Account__c FROM Form_Submission__c WHERE Id = :submissionId];
    }

    private static Integer relationCount() {
        return [SELECT COUNT() FROM ContactContactRelation WHERE Contact.LastName = 'Haddad'];
    }

    private static Map<String, Integer> relationPairs() {
        Map<String, Integer> pairs = new Map<String, Integer>();
        for (ContactContactRelation relation : [SELECT Contact.FirstName, RelatedContact.FirstName, PartyRoleRelation.RoleName FROM ContactContactRelation WHERE Contact.LastName = 'Haddad']) {
            String key = relation.Contact.FirstName + '>' + relation.RelatedContact.FirstName + ':' + relation.PartyRoleRelation.RoleName;
            pairs.put(key, (pairs.containsKey(key) ? pairs.get(key) : 0) + 1);
        }
        return pairs;
    }

    private static Boolean hasLogWithStatus(Id submissionId, String status) {
        return [SELECT COUNT() FROM Form_Submission_Conversion_Log__c WHERE (Form_Submission__c = :submissionId OR Parent_Form_Submission__c = :submissionId) AND Status__c = :status] > 0;
    }

    private static Boolean hasLogContaining(Id submissionId, String text) {
        for (Form_Submission_Conversion_Log__c log : [SELECT Log_Message__c FROM Form_Submission_Conversion_Log__c WHERE Form_Submission__c = :submissionId]) {
            if (log.Log_Message__c != null && log.Log_Message__c.contains(text)) return true;
        }
        return false;
    }
}
