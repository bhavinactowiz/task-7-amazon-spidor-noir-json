{
    "series_id":"init.preparations.body.atf.state.self['amzn1.dv.gti.f5b53647-e608-46ed-8228-a609fd9b2d7e'].compactGTI",
    
    "series_url":"init.preparations.head.seoMetadata.canonicalUrl",
    
    "title":"init.preparations.body.atf.state.detail.headerDetail['amzn1.dv.gti.f5b53647-e608-46ed-8228-a609fd9b2d7e'].parentTitle",
    
    "is_new_series":"init.preparations.body.btf.state.containers['amzn1.dv.gti.f5b53647-e608-46ed-8228-a609fd9b2d7e'][1].entities[1].entitlementCues.titleMetadataBadge.message",  #[[i want answer in bool]]
    
    "ranking":"init.preparations.body.atf.state.action.atf['amzn1.dv.gti.f5b53647-e608-46ed-8228-a609fd9b2d7e'].messages.highValueMessage.dvMessage.string",
    
    "synopsis":"init.preparations.body.atf.state.detail.headerDetail['amzn1.dv.gti.f5b53647-e608-46ed-8228-a609fd9b2d7e'].synopsis",
    
    "genres":[
        "init.preparations.body.atf.state.detail.headerDetail['amzn1.dv.gti.f5b53647-e608-46ed-8228-a609fd9b2d7e'].genres[0].text",
        "init.preparations.body.atf.state.detail.headerDetail['amzn1.dv.gti.f5b53647-e608-46ed-8228-a609fd9b2d7e'].genres[1].text",
        "init.preparations.body.atf.state.detail.headerDetail['amzn1.dv.gti.f5b53647-e608-46ed-8228-a609fd9b2d7e'].genres[2].text"
    ],
    
    "imdb_rating":"imdb_rating":"init.preparations.body.atf.state.imdb['amzn1.dv.gti.f5b53647-e608-46ed-8228-a609fd9b2d7e'].score",
    
    "release_year":"init.preparations.body.btf.state.detail.detail['amzn1.dv.gti.c4bd2658-32f6-460b-b9f5-b5ac66678003'].releaseYear",
    
    "total_seasons_count":"init.preparations.body.atf.strings.DV_WEB_ONE_SEASON",
    
    "content_advisory":[
        init.preparations.body.btf.state.metadata['amzn1.dv.gti.f5b53647-e608-46ed-8228-a609fd9b2d7e'].contentDescriptors]   ,
    # [[THIS IS A LIST AND I WANT ALL VALUESINTO LIST]]
    
    "audio_languages":["init.preparations.body.atf.state.detail.headerDetail['amzn1.dv.gti.f5b53647-e608-46ed-8228-a609fd9b2d7e'].audioTracks"],
    #[[i want all values from list]]
    
    "subtitles":["init.preparations.body.atf.state.detail.headerDetail['amzn1.dv.gti.f5b53647-e608-46ed-8228-a609fd9b2d7e'].subtitles"],
    #[[i want all values from list]]
    
    "creators_and_cast": {
        "directors":["init.preparations.body.atf.state.detail.headerDetail['amzn1.dv.gti.f5b53647-e608-46ed-8228-a609fd9b2d7e'].contributors.directors[0].name"], #[[i want all values from the list]]
        
        "producers":[
            "init.preparations.body.atf.state.detail.headerDetail['amzn1.dv.gti.f5b53647-e608-46ed-8228-a609fd9b2d7e'].contributors.producers[0].name"
        ],#[[i want all values from the list]]
        
        "cast":[
            "init.preparations.body.atf.state.detail.headerDetail['amzn1.dv.gti.f5b53647-e608-46ed-8228-a609fd9b2d7e'].contributors.cast[0].name"
        ],#[[i want all values from the list]]
        
        "studio":"init.preparations.body.atf.state.detail.headerDetail['amzn1.dv.gti.f5b53647-e608-46ed-8228-a609fd9b2d7e'].studios"
        #given data is in list but i want to data in str
    },
    
    "trailers_and_bonus":[
        {
           "title":"init.preparations.body.btf.state.containers['amzn1.dv.gti.f5b53647-e608-46ed-8228-a609fd9b2d7e'][0].entities[0].displayTitle" ,
           
           "video_stream_url":"init.preparations.body.btf.state.containers['amzn1.dv.gti.f5b53647-e608-46ed-8228-a609fd9b2d7e'][0].entities[0].link.url",
           #build the url using base url and remove the extra things like regin,eu, and the parameters clean the url properly "/region/eu/detail/0LKHFTAP63IJL8NOBLQX3OTHXM?ref_=atv_unknown"
           
           "thumbnail_url":"init.preparations.body.btf.state.containers['amzn1.dv.gti.f5b53647-e608-46ed-8228-a609fd9b2d7e'][0].entities[0].images.boxart.url",
           
           "content_rating":"init.preparations.body.btf.state.containers['amzn1.dv.gti.f5b53647-e608-46ed-8228-a609fd9b2d7e'][0].entities[0].maturityRatingBadge.displayText",
           
           "duration":"init.preparations.body.btf.state.containers['amzn1.dv.gti.f5b53647-e608-46ed-8228-a609fd9b2d7e'][0].entities[0].runtime"  
        }
    ] ,
    
    "seasons":[
        {
            "season_label":"init.preparations.body.atf.state.seasons['amzn1.dv.gti.f5b53647-e608-46ed-8228-a609fd9b2d7e'][0].displayName",
            
            "total_episodes_count":"init.preparations.body.btf.state.episodeList.totalCardSize", #i want in int
            
            "episodes": [
                {
                    "episode_number":"init.preparations.body.btf.state.detail.detail['amzn1.dv.gti.c4bd2658-32f6-460b-b9f5-b5ac66678003'].episodeNumber",
                    
                    "episode_title":"init.preparations.body.btf.state.detail.detail['amzn1.dv.gti.c4bd2658-32f6-460b-b9f5-b5ac66678003'].title",
                    
                    "episode_url":"init.preparations.body.atf.state.self['amzn1.dv.gti.c4bd2658-32f6-460b-b9f5-b5ac66678003'].link", #here some changes like for episode 1 its url is "/region/eu/detail/0QSWZT2NXRQWO9I2EXHFU3JYF7?ref_=atv_dp" but in second episode its change only 0QSWZT2NXRQWO9I2EXHFU3JYF7 this compactGTI so change it every episode
                    
                    "thumbnail_url":"init.preparations.body.btf.state.detail.detail['amzn1.dv.gti.c4bd2658-32f6-460b-b9f5-b5ac66678003'].images.covershot",
                    
                    "synopsis":"init.preparations.body.btf.state.detail.detail['amzn1.dv.gti.c4bd2658-32f6-460b-b9f5-b5ac66678003'].synopsis",
                    
                    "content_rating":"init.preparations.body.atf.state.metadata['amzn1.dv.gti.f5b53647-e608-46ed-8228-a609fd9b2d7e'].maturityRating.displayText",
                    
                    "duration":"init.preparations.body.btf.state.detail.detail['amzn1.dv.gti.c4bd2658-32f6-460b-b9f5-b5ac66678003'].duration",
                    
                    "release_date":"init.preparations.body.btf.state.detail.detail['amzn1.dv.gti.c4bd2658-32f6-460b-b9f5-b5ac66678003'].releaseDate"
                }
            ]
        }
    ]
    
}