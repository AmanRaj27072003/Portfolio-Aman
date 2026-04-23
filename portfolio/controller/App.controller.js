sap.ui.define([
    "sap/ui/core/mvc/Controller",
    "sap/m/Dialog",
    "sap/m/Button",
    "sap/m/VBox",
    "sap/m/HBox",
    "sap/m/Text",
    "sap/m/Title",
    "sap/m/List",
    "sap/m/StandardListItem",
    "sap/m/ObjectStatus",
    "sap/m/Label",
    "sap/ui/core/Icon"
], function(Controller, Dialog, Button, VBox, HBox, Text, Title, List, StandardListItem, ObjectStatus, Label, Icon) {
    "use strict";

    return Controller.extend("portfolio.controller.App", {
        
        onInit: function() {
            // Controller initialization
        },

        onEducationPress: function() {
            var oDialog = new Dialog({
                title: "Education",
                contentWidth: "500px",
                content: new VBox({
                    class: "sapUiSmallMargin",
                    items: [
                        new VBox({
                            class: "sapUiSmallMarginBottom",
                            items: [
                                new Title({ text: "Birla Institute of Technology, Mesra", level: "H4" }),
                                new Text({ text: "Ranchi, Jharkhand" }),
                                new ObjectStatus({ text: "July 2021 - June 2025", state: "Information" }),
                                new ObjectStatus({ text: "BTECH in Computer Science | CGPA: 7.75", state: "Success", class: "sapUiTinyMarginTop" })
                            ]
                        }),
                        new VBox({
                            class: "sapUiMediumMarginTop",
                            items: [
                                new Title({ text: "Delhi Public School, B.S.City", level: "H4" }),
                                new Text({ text: "Bokaro, Jharkhand" }),
                                new ObjectStatus({ text: "June 2018 - March 2020", state: "Information" }),
                                new ObjectStatus({ text: "12th PCM | Percentage: 93%", state: "Success", class: "sapUiTinyMarginTop" })
                            ]
                        })
                    ]
                }),
                beginButton: new Button({
                    text: "Close",
                    press: function() {
                        oDialog.close();
                    }
                }),
                afterClose: function() {
                    oDialog.destroy();
                }
            });
            oDialog.open();
        },

        onExperiencePress: function() {
            var oDialog = new Dialog({
                title: "Experience",
                contentWidth: "550px",
                content: new VBox({
                    class: "sapUiSmallMargin",
                    items: [
                        new HBox({
                            justifyContent: "SpaceBetween",
                            alignItems: "Center",
                            items: [
                                new Title({ text: "Scholar @SAP : DMC BLR10", level: "H4" }),
                                new ObjectStatus({ text: "2025 - Present", state: "Success" })
                            ]
                        }),
                        new List({
                            showSeparators: "None",
                            items: [
                                new StandardListItem({ title: "Developed and optimized basic backend microservices using Go Language", icon: "sap-icon://accept" }),
                                new StandardListItem({ title: "Extensive knowledge in Tricentis Tosca and also worked on Playwright", icon: "sap-icon://accept" }),
                                new StandardListItem({ title: "Managed Version Control and collaborative workflows using Github", icon: "sap-icon://accept" }),
                                new StandardListItem({ title: "Complete knowledge of our product Digital Manufacturing Cloud", icon: "sap-icon://accept" })
                            ]
                        }),
                        new VBox({
                            class: "sapUiSmallMarginTop",
                            items: [
                                new HBox({
                                    items: [
                                        new Label({ text: "Languages:", design: "Bold" }),
                                        new Text({ text: " Go, Java" })
                                    ]
                                }),
                                new HBox({
                                    items: [
                                        new Label({ text: "Tools:", design: "Bold" }),
                                        new Text({ text: " Bruno, Tricentis Tosca, Playwright, GitHub" })
                                    ]
                                })
                            ]
                        })
                    ]
                }),
                beginButton: new Button({
                    text: "Close",
                    press: function() {
                        oDialog.close();
                    }
                }),
                afterClose: function() {
                    oDialog.destroy();
                }
            });
            oDialog.open();
        },

        onSkillsPress: function() {
            var oDialog = new Dialog({
                title: "Skills",
                contentWidth: "600px",
                content: new VBox({
                    class: "sapUiSmallMargin",
                    items: [
                        new VBox({
                            class: "sapUiSmallMarginBottom",
                            items: [
                                new Label({ text: "Programming Languages", design: "Bold" }),
                                new HBox({
                                    wrap: "Wrap",
                                    items: [
                                        new ObjectStatus({ text: "Java", state: "Information", inverted: true, class: "sapUiTinyMarginEnd" }),
                                        new ObjectStatus({ text: "SQL", state: "Information", inverted: true, class: "sapUiTinyMarginEnd" }),
                                        new ObjectStatus({ text: "C/C++", state: "Information", inverted: true })
                                    ]
                                })
                            ]
                        }),
                        new VBox({
                            class: "sapUiSmallMarginBottom",
                            items: [
                                new Label({ text: "Technologies", design: "Bold" }),
                                new HBox({
                                    wrap: "Wrap",
                                    items: [
                                        new ObjectStatus({ text: "React JS", state: "Success", inverted: true, class: "sapUiTinyMarginEnd" }),
                                        new ObjectStatus({ text: "Node JS", state: "Success", inverted: true, class: "sapUiTinyMarginEnd" }),
                                        new ObjectStatus({ text: "Express JS", state: "Success", inverted: true, class: "sapUiTinyMarginEnd" }),
                                        new ObjectStatus({ text: "MongoDB", state: "Success", inverted: true, class: "sapUiTinyMarginEnd" }),
                                        new ObjectStatus({ text: "Bootstrap", state: "Success", inverted: true, class: "sapUiTinyMarginEnd" }),
                                        new ObjectStatus({ text: "DevOps", state: "Success", inverted: true })
                                    ]
                                })
                            ]
                        }),
                        new VBox({
                            class: "sapUiSmallMarginBottom",
                            items: [
                                new Label({ text: "Technical Skills", design: "Bold" }),
                                new HBox({
                                    wrap: "Wrap",
                                    items: [
                                        new ObjectStatus({ text: "Data Structures", state: "Warning", inverted: true, class: "sapUiTinyMarginEnd" }),
                                        new ObjectStatus({ text: "Computer Networks", state: "Warning", inverted: true, class: "sapUiTinyMarginEnd" }),
                                        new ObjectStatus({ text: "Database Management", state: "Warning", inverted: true, class: "sapUiTinyMarginEnd" }),
                                        new ObjectStatus({ text: "Operating System", state: "Warning", inverted: true, class: "sapUiTinyMarginEnd" }),
                                        new ObjectStatus({ text: "OOPs", state: "Warning", inverted: true })
                                    ]
                                })
                            ]
                        }),
                        new VBox({
                            class: "sapUiSmallMarginBottom",
                            items: [
                                new Label({ text: "Tools and Platforms", design: "Bold" }),
                                new HBox({
                                    wrap: "Wrap",
                                    items: [
                                        new ObjectStatus({ text: "Git", state: "None", inverted: true, class: "sapUiTinyMarginEnd" }),
                                        new ObjectStatus({ text: "GitHub", state: "None", inverted: true, class: "sapUiTinyMarginEnd" }),
                                        new ObjectStatus({ text: "Postman API", state: "None", inverted: true, class: "sapUiTinyMarginEnd" }),
                                        new ObjectStatus({ text: "VS-Code", state: "None", inverted: true, class: "sapUiTinyMarginEnd" }),
                                        new ObjectStatus({ text: "IntelliJ IDEA", state: "None", inverted: true })
                                    ]
                                })
                            ]
                        }),
                        new VBox({
                            items: [
                                new Label({ text: "Soft Skills", design: "Bold" }),
                                new HBox({
                                    wrap: "Wrap",
                                    items: [
                                        new ObjectStatus({ text: "Organised", state: "Success", inverted: true, class: "sapUiTinyMarginEnd" }),
                                        new ObjectStatus({ text: "Leadership", state: "Success", inverted: true, class: "sapUiTinyMarginEnd" }),
                                        new ObjectStatus({ text: "Communication", state: "Success", inverted: true, class: "sapUiTinyMarginEnd" }),
                                        new ObjectStatus({ text: "Problem-solving", state: "Success", inverted: true, class: "sapUiTinyMarginEnd" }),
                                        new ObjectStatus({ text: "Team Worker", state: "Success", inverted: true })
                                    ]
                                })
                            ]
                        })
                    ]
                }),
                beginButton: new Button({
                    text: "Close",
                    press: function() {
                        oDialog.close();
                    }
                }),
                afterClose: function() {
                    oDialog.destroy();
                }
            });
            oDialog.open();
        },

        onAchievementsPress: function() {
            var oDialog = new Dialog({
                title: "Achievements",
                contentWidth: "550px",
                content: new VBox({
                    class: "sapUiSmallMargin",
                    items: [
                        new HBox({
                            alignItems: "Start",
                            class: "sapUiSmallMarginBottom",
                            items: [
                                new Icon({ src: "sap-icon://competitor", size: "2rem", color: "#E9730C", class: "sapUiSmallMarginEnd" }),
                                new VBox({
                                    items: [
                                        new Title({ text: "Best Paper Presentation Award", level: "H5" }),
                                        new Text({ text: "Research Paper: Optimizing Renewable Energy System through Advanced Machine Learning Algorithms" }),
                                        new Text({ text: "National Conference on Recent Trends in Space Technology (RTST-2024) by ISRO - MNIT RAC-S, MNIT JAIPUR", class: "sapUiTinyMarginTop" }),
                                        new Text({ text: "Engaged over 200 students", class: "sapUiTinyMarginTop" })
                                    ]
                                })
                            ]
                        }),
                        new HBox({
                            alignItems: "Start",
                            class: "sapUiMediumMarginTop",
                            items: [
                                new Icon({ src: "sap-icon://badge", size: "2rem", color: "#BB0000", class: "sapUiSmallMarginEnd" }),
                                new VBox({
                                    items: [
                                        new Title({ text: "Gold Medal - Inter-College Cricket Tournament", level: "H5" }),
                                        new Text({ text: "Cavorts 2024 - Competition between more than 15 teams" })
                                    ]
                                })
                            ]
                        })
                    ]
                }),
                beginButton: new Button({
                    text: "Close",
                    press: function() {
                        oDialog.close();
                    }
                }),
                afterClose: function() {
                    oDialog.destroy();
                }
            });
            oDialog.open();
        },

        onResponsibilityPress: function() {
            var oDialog = new Dialog({
                title: "Position of Responsibility",
                contentWidth: "550px",
                content: new VBox({
                    class: "sapUiSmallMargin",
                    items: [
                        new VBox({
                            class: "sapUiSmallMarginBottom",
                            items: [
                                new Title({ text: "General Secretary", level: "H4" }),
                                new Text({ text: "The Cultural Committee" }),
                                new ObjectStatus({ text: "April 2024 - April 2025", state: "Information" }),
                                new List({
                                    showSeparators: "None",
                                    items: [
                                        new StandardListItem({ title: "Handling all documentation and administrative tasks", icon: "sap-icon://task" }),
                                        new StandardListItem({ title: "Lead of the sponsorship team", icon: "sap-icon://lead" }),
                                        new StandardListItem({ title: "Coordinates cultural events and manages operations", icon: "sap-icon://activity-items" })
                                    ]
                                })
                            ]
                        }),
                        new VBox({
                            class: "sapUiMediumMarginTop sapUiSmallMarginBottom",
                            items: [
                                new Title({ text: "Campus Ambassador", level: "H4" }),
                                new Text({ text: "Kshitij IIT Kharagpur" }),
                                new ObjectStatus({ text: "October 2022 - February 2023", state: "Information" }),
                                new List({
                                    showSeparators: "None",
                                    items: [
                                        new StandardListItem({ title: "Coordinated events as CA, enhancing leadership skills", icon: "sap-icon://collaborate" })
                                    ]
                                })
                            ]
                        }),
                        new VBox({
                            class: "sapUiMediumMarginTop",
                            items: [
                                new Title({ text: "Volunteer - SYMPOSIA-ISRS-JC 2023", level: "H4" }),
                                new ObjectStatus({ text: "16th August 2023", state: "Information" }),
                                new List({
                                    showSeparators: "None",
                                    items: [
                                        new StandardListItem({ title: "Lead of design and decoration team for National Remote Sensing Day", icon: "sap-icon://palette" })
                                    ]
                                })
                            ]
                        })
                    ]
                }),
                beginButton: new Button({
                    text: "Close",
                    press: function() {
                        oDialog.close();
                    }
                }),
                afterClose: function() {
                    oDialog.destroy();
                }
            });
            oDialog.open();
        }
    });
});