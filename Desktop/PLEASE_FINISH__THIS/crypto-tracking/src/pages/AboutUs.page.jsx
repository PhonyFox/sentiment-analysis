import React from "react";
import aboutImg from '../assets/images/24_7.png'

const AboutUsPage = () => {
    return (
        <div className='container'>
            <div className='row'>
                <div className='col-12 p-3 rounded'>
                    <h3>About Us</h3>
                </div>
            </div>
            <div className='row align-items-center'>
                <div className='col-md-8'>
                    Welcome to our website!

                    We are a passionate team of developers, designers, and thinkers dedicated to building meaningful digital experiences.

                    Our journey began with a simple idea: to create technology that makes life easier and more enjoyable for everyone.

                    Over the years, we’ve worked with clients from all over the world, helping them bring their visions to life.

                    Whether it's developing web applications, designing intuitive interfaces, or offering technical support, we strive to deliver excellence in everything we do.

                    Our team believes in collaboration, innovation, and continuous improvement.

                    We embrace challenges as opportunities to grow and learn.

                    Every project we take on is driven by curiosity and fueled by creativity.

                    Our goal is not just to build products, but to build relationships based on trust and transparency.

                    Outside of work, we enjoy exploring new technologies, contributing to open-source projects, and sharing knowledge with the community.

                    We are committed to staying up-to-date with the latest trends and tools in the tech world so that we can offer the best solutions to our clients.

                    Thank you for visiting our website.

                    We look forward to working with you and creating something amazing together!

                </div>
                <div className='col-md-4 text-center'>
                    <img src={aboutImg} alt="About Us" className="about-img"/>
                </div>
            </div>
        </div>
    )
}

export default AboutUsPage;