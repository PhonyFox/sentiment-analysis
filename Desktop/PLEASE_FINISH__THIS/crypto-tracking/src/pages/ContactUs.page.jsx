import React from "react";
import contactImg from "../assets/images/contact.png"

const ContactUsPage = () => {
    return (
        <div className='container'>
            <div className='row'>
                <div className='col-12 p-3 rounded'>
                    <h3>Contact Us</h3>
                </div>
            </div>
            <div className='row align-items-center'>
                <div className='col-md-8'>
                    <div className='mt-3'>
                        <h3 className='text-primary'>How to contact us</h3>
                        <h5>+98 922 192 7248</h5>
                        <h6>+21 22 22 2222</h6>
                    </div>
                    <div className="mb-3 mt-4">
                        <label className="form-label">Your name</label>
                        <input type="text" className="form-control"
                               placeholder="Please enter your name" />
                    </div>
                    <div className="mb-3">
                        <label className="form-label">Your message</label>
                        <input type="text" className="form-control"
                               placeholder="Please enter your message" />
                    </div>
                    <button className="btn btn-outline-primary ms-3">Send</button>
                </div>
                <div className='col-md-4 text-center'>
                    <img src={contactImg} alt="About Us" className="about-img"/>
                </div>
            </div>
        </div>
    )
}

export default ContactUsPage;